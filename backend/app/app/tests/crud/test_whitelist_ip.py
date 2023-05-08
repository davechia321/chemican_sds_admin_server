from sqlalchemy.orm import Session

from app import crud
from app.schemas.whitelist_ip import WhitelistIpCreate, WhitelistIpUpdate


def test_create_whtelist_ip(
    db: Session, teardown_before_test, create_company, teardown
) -> None:
    whitelist_ip_in = WhitelistIpCreate(
        company_id=create_company.uuid, ip_address="127.0.0.1", name="test",
    )
    whitelist_ip = crud.whitelist_ip.create(db, obj_in=whitelist_ip_in)
    db.commit()
    assert whitelist_ip.company_id == whitelist_ip_in.company_id
    assert whitelist_ip.ip_address == whitelist_ip_in.ip_address
    assert whitelist_ip.name == whitelist_ip_in.name


def test_update_whitelist_ip(
    db: Session, teardown_before_test, create_company, create_whitelist_ip, teardown
) -> None:
    prev_whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
        db=db, company_id=create_company.uuid, ip_address=create_whitelist_ip.ip_address
    )
    whitelist_ip_in = WhitelistIpUpdate(
        company_id=create_company.uuid,
        ip_address=prev_whitelist_ip.ip_address,
        name="test after",
    )
    crud.whitelist_ip.update(db, db_obj=prev_whitelist_ip, obj_in=whitelist_ip_in)
    db.commit()

    next_whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
        db=db, company_id=create_company.uuid, ip_address=whitelist_ip_in.ip_address
    )
    if next_whitelist_ip is None:
        raise Exception

    assert next_whitelist_ip.company_id == whitelist_ip_in.company_id
    assert next_whitelist_ip.ip_address == whitelist_ip_in.ip_address
    assert next_whitelist_ip.name == whitelist_ip_in.name


def test_get_by_company_id_and_ip_address_success(
    db: Session, teardown_before_test, create_company, create_whitelist_ip, teardown
) -> None:
    whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
        db=db, company_id=create_company.uuid, ip_address=create_whitelist_ip.ip_address
    )

    assert whitelist_ip is not None
    assert whitelist_ip.company_id == create_whitelist_ip.company_id
    assert whitelist_ip.ip_address == create_whitelist_ip.ip_address
    assert whitelist_ip.name == create_whitelist_ip.name


def test_get_multi_by_company_id_success(
    db: Session, teardown_before_test, create_company, create_whitelist_ip, teardown
) -> None:
    whitelist_ips = crud.whitelist_ip.get_multi_by_company_id(
        db=db, company_id=create_company.uuid
    )

    assert len(whitelist_ips) == 1
    assert whitelist_ips[0].company_id == create_whitelist_ip.company_id
    assert whitelist_ips[0].ip_address == create_whitelist_ip.ip_address
    assert whitelist_ips[0].name == create_whitelist_ip.name


def test_get_multi_by_company_id_fail(
    db: Session, teardown_before_test, create_company, create_whitelist_ip, teardown
) -> None:
    whitelist_ips = crud.whitelist_ip.get_multi_by_company_id(
        db=db, company_id="not_exist_company_id"
    )

    assert len(whitelist_ips) == 0


def test_delete_whitelist_ip(
    db: Session, teardown_before_test, create_company, create_whitelist_ip, teardown
) -> None:
    whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
        db=db, company_id=create_company.uuid, ip_address=create_whitelist_ip.ip_address
    )
    if whitelist_ip is None:
        raise Exception

    crud.whitelist_ip.delete(
        db, company_id=create_company.uuid, ip_address=whitelist_ip.ip_address
    )
    db.commit()
    whitelist_ip = crud.whitelist_ip.get_by_company_id_and_ip_address(
        db=db, company_id=create_company.uuid, ip_address=create_whitelist_ip.ip_address
    )
    assert whitelist_ip is None


def test_delete_company_whitelist_ips(
    db: Session, teardown_before_test, create_company, create_whitelist_ip, teardown
) -> None:
    whitelist_ips = crud.whitelist_ip.get_multi_by_company_id(
        db=db, company_id=create_company.uuid
    )
    assert len(whitelist_ips) == 1

    crud.whitelist_ip.delete_company_whitelist_ips(db, company_id=create_company.uuid)
    db.commit()
    whitelist_ips = crud.whitelist_ip.get_multi_by_company_id(
        db=db, company_id=create_company.uuid
    )
    assert len(whitelist_ips) == 0
