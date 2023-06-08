"""add_updated_at_auto_update

Revision ID: ff673cc99c3b
Revises: 1b60b72af8db
Create Date: 2023-06-08 11:05:17.607057

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "ff673cc99c3b"
down_revision = "1b60b72af8db"
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
CREATE FUNCTION set_updated_at() RETURNS TRIGGER AS $$
BEGIN
    IF (TG_OP = 'UPDATE') THEN
        NEW.updated_at := now();
        return NEW;
    END IF;
END;
$$ LANGUAGE plpgsql;"""
    )
    op.execute(
        'CREATE TRIGGER trigger_user_updated_at BEFORE UPDATE ON "user" FOR EACH ROW EXECUTE PROCEDURE set_updated_at();'
    )
    op.execute(
        "CREATE TRIGGER trigger_assistant_log_updated_at BEFORE UPDATE ON assistant_log FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_assistant_log_assort_updated_at BEFORE UPDATE ON assistant_log_assort FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_assistant_log_cannot_analysis_updated_at BEFORE UPDATE ON assistant_log_cannot_analysis FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_assistant_log_cross_check_updated_at BEFORE UPDATE ON assistant_log_cross_check FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_assistant_log_section8_updated_at BEFORE UPDATE ON assistant_log_section8 FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_company_updated_at BEFORE UPDATE ON company FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_updated_at BEFORE UPDATE ON sds FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_product_updated_at BEFORE UPDATE ON sds_product FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section14_updated_at BEFORE UPDATE ON sds_section14 FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section15_updated_at BEFORE UPDATE ON sds_section15 FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section15_cas_updated_at BEFORE UPDATE ON sds_section15_cas FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section15_material_updated_at BEFORE UPDATE ON sds_section15_material FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section1_importer_updated_at BEFORE UPDATE ON sds_section1_importer FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section1_manufacturer_updated_at BEFORE UPDATE ON sds_section1_manufacturer FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section2_ghs_updated_at BEFORE UPDATE ON sds_section2_ghs FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section2_ghs_reproductive_toxicity_updated_at BEFORE UPDATE ON sds_section2_ghs_reproductive_toxicity FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section2_ghs_toxicity_repeated_exposure_updated_at BEFORE UPDATE ON sds_section2_ghs_toxicity_repeated_exposure FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section2_ghs_toxicity_single_exposure_updated_at BEFORE UPDATE ON sds_section2_ghs_toxicity_single_exposure FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section2_label_updated_at BEFORE UPDATE ON sds_section2_label FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section3_updated_at BEFORE UPDATE ON sds_section3 FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section3_cas_updated_at BEFORE UPDATE ON sds_section3_cas FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section8_updated_at BEFORE UPDATE ON sds_section8 FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section8_acgih_updated_at BEFORE UPDATE ON sds_section8_acgih FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section8_acgih_cas_updated_at BEFORE UPDATE ON sds_section8_acgih_cas FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section8_acgih_material_updated_at BEFORE UPDATE ON sds_section8_acgih_material FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section8_dnel_dmel_updated_at BEFORE UPDATE ON sds_section8_dnel_dmel FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section8_dnel_dmel_cas_updated_at BEFORE UPDATE ON sds_section8_dnel_dmel_cas FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section8_dnel_dmel_material_updated_at BEFORE UPDATE ON sds_section8_dnel_dmel_material FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section8_jsoh_updated_at BEFORE UPDATE ON sds_section8_jsoh FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section8_jsoh_cas_updated_at BEFORE UPDATE ON sds_section8_jsoh_cas FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section8_jsoh_material_updated_at BEFORE UPDATE ON sds_section8_jsoh_material FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_section9_updated_at BEFORE UPDATE ON sds_section9 FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    op.execute(
        "CREATE TRIGGER trigger_sds_type_updated_at BEFORE UPDATE ON sds_type FOR EACH ROW EXECUTE PROCEDURE set_updated_at();"
    )
    pass


def downgrade():
    op.execute('DROP TRIGGER trigger_user_updated_at ON "user";')
    op.execute("DROP TRIGGER trigger_assistant_log_updated_at ON assistant_log;")
    op.execute(
        "DROP TRIGGER trigger_assistant_log_assort_updated_at ON assistant_log_assort;"
    )
    op.execute(
        "DROP TRIGGER trigger_assistant_log_cannot_analysis_updated_at ON assistant_log_cannot_analysis;"
    )
    op.execute(
        "DROP TRIGGER trigger_assistant_log_cross_check_updated_at ON assistant_log_cross_check;"
    )
    op.execute(
        "DROP TRIGGER trigger_assistant_log_section8_updated_at ON assistant_log_section8;"
    )
    op.execute("DROP TRIGGER trigger_company_updated_at ON company;")
    op.execute("DROP TRIGGER trigger_sds_updated_at ON sds;")
    op.execute("DROP TRIGGER trigger_sds_product_updated_at ON sds_product;")
    op.execute("DROP TRIGGER trigger_sds_section14_updated_at ON sds_section14;")
    op.execute("DROP TRIGGER trigger_sds_section15_updated_at ON sds_section15;")
    op.execute(
        "DROP TRIGGER trigger_sds_section15_cas_updated_at ON sds_section15_cas;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section15_material_updated_at ON sds_section15_material;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section1_importer_updated_at ON sds_section1_importer;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section1_manufacturer_updated_at ON sds_section1_manufacturer;"
    )
    op.execute("DROP TRIGGER trigger_sds_section2_ghs_updated_at ON sds_section2_ghs;")
    op.execute(
        "DROP TRIGGER trigger_sds_section2_ghs_reproductive_toxicity_updated_at ON sds_section2_ghs_reproductive_toxicity;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section2_ghs_toxicity_repeated_exposure_updated_at ON sds_section2_ghs_toxicity_repeated_exposure;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section2_ghs_toxicity_single_exposure_updated_at ON sds_section2_ghs_toxicity_single_exposure;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section2_label_updated_at ON sds_section2_label;"
    )
    op.execute("DROP TRIGGER trigger_sds_section3_updated_at ON sds_section3;")
    op.execute("DROP TRIGGER trigger_sds_section3_cas_updated_at ON sds_section3_cas;")
    op.execute("DROP TRIGGER trigger_sds_section8_updated_at ON sds_section8;")
    op.execute(
        "DROP TRIGGER trigger_sds_section8_acgih_updated_at ON sds_section8_acgih;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section8_acgih_cas_updated_at ON sds_section8_acgih_cas;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section8_acgih_material_updated_at ON sds_section8_acgih_material;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section8_dnel_dmel_updated_at ON sds_section8_dnel_dmel;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section8_dnel_dmel_cas_updated_at ON sds_section8_dnel_dmel_cas;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section8_dnel_dmel_material_updated_at ON sds_section8_dnel_dmel_material;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section8_jsoh_updated_at ON sds_section8_jsoh;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section8_jsoh_cas_updated_at ON sds_section8_jsoh_cas;"
    )
    op.execute(
        "DROP TRIGGER trigger_sds_section8_jsoh_material_updated_at ON sds_section8_jsoh_material;"
    )
    op.execute("DROP TRIGGER trigger_sds_section9_updated_at ON sds_section9;")
    op.execute("DROP TRIGGER trigger_sds_type_updated_at ON sds_type;")
    op.execute("DROP FUNCTION IF EXISTS set_updated_at;")
    pass
