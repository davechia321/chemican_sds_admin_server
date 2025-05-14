import logging

from fastapi import FastAPI

from app.core.config import settings
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.asgi import OpenTelemetryMiddleware
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.psycopg2 import Psycopg2Instrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor
from opentelemetry.instrumentation.urllib3 import URLLib3Instrumentor
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

import google.auth
import google.auth.transport.requests
import grpc
from google.auth.transport.grpc import AuthMetadataPlugin

cloud_trace_host = "telemetry.googleapis.com"

def setup_tracing(app: FastAPI) -> None:
    """OpenTelemetryの設定を行う。
    設定の大半は環境変数から行う。
    https://opentelemetry.io/docs/specs/otel/configuration/sdk-environment-variables/

    Cloud Trace向けの設定の詳細は https://cloud.google.com/trace/docs/migrate-to-otlp-endpoints?hl=ja#telemetry_replace-python を参照。
    
    Tracingの判定に使用する環境変数は次の通り。環境変数がない場合は tracing を行わない。
    + OTEL_EXPORTER_OTLP_ENDPOINT: 例)http://localhost:4317, この環境変数がある場合OTLPで接続する。ローカル用。
        + Cloud Traceの場合は telemetry.googleapis.comを含む場合、 Cloud Trace向けの設定を行う。

    設定を推奨する環境変数と設定例は次のとおり。
    + OTEL_SERVICE_NAME: サービス名
    + OTEL_RESOURCE_ATTRIBUTES: deployment.environment.name=<環境名>,gcp.project_id=PROJECT_ID(Cloud Traceの場合) 
        + 他はhttps://opentelemetry.io/docs/specs/semconv/resource/#semantic-attributes-with-dedicated-environment-variable を参考
    + OTEL_TRACES_SAMPLER: parentbased_traceidratio (サンプリングレートを指定する設定)
    + OTEL_TRACES_SAMPLER_ARG: 0.01-1 (parentbased_traceidratioの場合のサンプリングレート)
    """

    if settings.OTEL_EXPORTER_OTLP_ENDPOINT is None:
        logging.info("no tracing")
        return

    if cloud_trace_host in settings.OTEL_EXPORTER_OTLP_ENDPOINT:
        logging.info("setup tracing with Cloud Trace via OTLP")
        exporter = init_for_cloudtrace()
    else:
        logging.info("setup tracing with plain OTLP")
        exporter = OTLPSpanExporter()

    span_processor = BatchSpanProcessor(span_exporter=exporter)
    tracer_provider = TracerProvider()
    tracer_provider.add_span_processor(span_processor=span_processor)
    # set tracer as global
    trace.set_tracer_provider(tracer_provider)

    # setup instrumentation
    # https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/fastapi/fastapi.html
    FastAPIInstrumentor.instrument_app(app)
    # https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/asgi/asgi.html
    OpenTelemetryMiddleware(app)
    # https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/sqlalchemy/sqlalchemy.html
    SQLAlchemyInstrumentor().instrument(enable_commenter=True, commenter_options={})
    # https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/psycopg2/psycopg2.html
    Psycopg2Instrumentor().instrument(enable_commenter=True, commenter_options={})
    # see about excludes and url filter -> https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/urllib3/urllib3.html
    URLLib3Instrumentor().instrument() 
    # see about excludes -> https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/requests/requests.html
    RequestsInstrumentor().instrument()

def init_for_cloudtrace() -> OTLPSpanExporter:
    """Cloud Traceの認証情報の設定を行う
    """
    # Retrieve and store Google application-default credentials
    credentials, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    # Request used to refresh credentials upon expiry
    request = google.auth.transport.requests.Request()

    # Supply the request and credentials to AuthMetadataPlugin
    # AuthMeatadataPlugin inserts credentials into each request
    auth_metadata_plugin = AuthMetadataPlugin(credentials=credentials, request=request)

    # Initialize gRPC channel credentials using the AuthMetadataPlugin
    channel_creds = grpc.composite_channel_credentials(
        grpc.ssl_channel_credentials(),
        grpc.metadata_call_credentials(auth_metadata_plugin),
    )

    # Update the previously created OTLP gRPC span exporter to add authorization
    # credentials
    otlp_grpc_exporter = OTLPSpanExporter(credentials=channel_creds)

    return otlp_grpc_exporter
