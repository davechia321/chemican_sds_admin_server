import { store } from '@/store/index';
import { ref } from 'vue';

import { Sds } from '@/interfaces/model/general/sds';
import { NewSds } from '@/lib/constructor/model/general/sds';
import { readCompany } from '@/store/main/getters';
import { commitSetCompany } from '@/store/main/mutations';

import {
  dispatchDeleteCompanySdses,
  dispatchGetCompanySds,
  dispatchGetCompanySdsPdf,
  dispatchGetCompanySdses,
  dispatchGetCompanySdsesCount,
  dispatchUpdateCompanySds,
} from '@/store/main/actionsMain';
import {
  UpdateCompanySdsRequestBody,
} from '@/interfaces/api/general/company';

export interface SdsTable extends Sds {
    check: boolean;
  }

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export const useSdsComposable = (): any => {
  const sds = ref<SdsTable>({ ...NewSds, check: false });
  const sdses = ref<Array<SdsTable>>([]);
  const total = ref<number>(0);
  const pdfBlob = ref<string>('');

  const fetchCompanySdsesCount = async (data: {
    companyId: string;
    keywordList: string[];
  }): Promise<void> => {
    const res = await dispatchGetCompanySdsesCount(store, data);
    if (res) {
      commitSetCompany(store, {
        ...readCompany(store),
        uploaded_file_number: res.data.total,
      });
    }
  };

  const fetchCompanySdsesCountWithCondition = async (data: {
    companyId: string;
    keywordList: string[];
    statusIdList?: number[];
  }): Promise<void> => {
    const res = await dispatchGetCompanySdsesCount(store, data);
    if (res) {
      total.value = res.data.total;
    }
  };
    
  const fetchSdsPdf = async (data: {
    companyId: string;
    sdsId: string;
  }): Promise<void> => {
    console.log(data);
    const res = await dispatchGetCompanySdsPdf(store, {
        companyId: data.companyId,
        fileUuid: data.sdsId,
      });
      if (res) {
        pdfBlob.value = `data:application/pdf;base64,${res.data.data}`;
      }
  };

  const fetchCompanySdses = async (data: {
      companyId: string;
      page: number;
      limit: number;
      showDeletedSds: boolean;
      keywordList: string[];
      statusIdList?: number[];
  }): Promise<void> => {
    sdses.value.splice(0);
    
    const res = await dispatchGetCompanySdses(store, {
        limit: data.limit,
        page: data.page,
        keywordList: data.keywordList,
        companyId: data.companyId,
        statusIdList: data.statusIdList,
      });
      if (res) {
        sdses.value.push(
          ...res.data.sdses.map((x) => {
            return { ...x, check: false };
          })
        );
      }
  };

  const fetchCompanySds = async (data: {
    sdsId: string;
  }): Promise<void> => {
    const res = await dispatchGetCompanySds(store, {
      sdsId: data.sdsId,
      companyId: store.state.main.company.uuid,
    });
    if (res) {
      sds.value.id = res.data.sds.id;
      sds.value.uuid = res.data.sds.uuid;
      sds.value.name = res.data.sds.name;
      sds.value.note = res.data.sds.note;
      sds.value.company_id = res.data.sds.company_id;
      sds.value.status_id = res.data.sds.status_id;
      sds.value.updated_by = res.data.sds.updated_by;
      sds.value.timestamp = res.data.sds.timestamp;
      sds.value.published_at = res.data.sds.published_at;
      sds.value.revised_at = res.data.sds.revised_at;
      sds.value.created_at = res.data.sds.created_at;
      sds.value.updated_at = res.data.sds.updated_at;
      sds.value.deleted_at = res.data.sds.deleted_at;
      sds.value.sds_section14 = res.data.sds.sds_section14;
      sds.value.sds_section8_list = res.data.sds.sds_section8_list;
      sds.value.sds_products = res.data.sds.sds_products.map((x) => {
          return {
          id: x.id,
          sds_id: x.sds_id,
          name: x.name,
          created_at: x.created_at,
          updated_at: x.updated_at,
          deleted_at: x.deleted_at,
          sds_section1_importers: x.sds_section1_importers.map((im) => {
            return {
              id: im.id,
              sds_id: im.sds_id,
              sds_product_id: im.sds_product_id,
              name: im.name,
              phone: im.phone,
              address: im.address,
              email: im.email,
              created_at: im.created_at,
              updated_at: im.updated_at,
              deleted_at: im.deleted_at,
            };
          }),
          sds_section1_manufacturers: x.sds_section1_manufacturers.map((im) => {
              return {
              id: im.id,
              sds_id: im.sds_id,
              sds_product_id: im.sds_product_id,
              name: im.name,
              phone: im.phone,
              address: im.address,
              email: im.email,
              created_at: im.created_at,
              updated_at: im.updated_at,
              deleted_at: im.deleted_at,
              };
          }),
          sds_section2_ghs: {
              id: x.sds_section2_ghs.id,
              sds_id: x.sds_section2_ghs.sds_id,
              sds_product_id: x.sds_section2_ghs.sds_product_id,
              explosives: x.sds_section2_ghs.explosives,
              flammable_gases: x.sds_section2_ghs.flammable_gases,
              aerosols: x.sds_section2_ghs.aerosols,
              oxidizing_gases: x.sds_section2_ghs.oxidizing_gases,
              gases_under_pressure: x.sds_section2_ghs.gases_under_pressure,
              flammable_liquids: x.sds_section2_ghs.flammable_liquids,
              flammable_solids: x.sds_section2_ghs.flammable_solids,
              self_reactive: x.sds_section2_ghs.self_reactive,
              pyrophoric_liquids: x.sds_section2_ghs.pyrophoric_liquids,
              pyrophoric_solids: x.sds_section2_ghs.pyrophoric_solids,
              self_heating: x.sds_section2_ghs.self_heating,
              substances_and_mixtures: x.sds_section2_ghs.substances_and_mixtures,
              oxidizing_liquids: x.sds_section2_ghs.oxidizing_liquids,
              oxidizing_solids: x.sds_section2_ghs.oxidizing_solids,
              organic_peroxides: x.sds_section2_ghs.organic_peroxides,
              corrosive_to_metals: x.sds_section2_ghs.corrosive_to_metals,
              desensitized_explosives: x.sds_section2_ghs.desensitized_explosives,
              acute_toxicity_oral: x.sds_section2_ghs.acute_toxicity_oral,
              acute_toxicity_dermal: x.sds_section2_ghs.acute_toxicity_dermal,
              acute_toxicity_inhalation_gases:
              x.sds_section2_ghs.acute_toxicity_inhalation_gases,
              acute_toxicity_inhalation_vapours:
              x.sds_section2_ghs.acute_toxicity_inhalation_vapours,
              acute_toxicity_inhalation_dusts:
              x.sds_section2_ghs.acute_toxicity_inhalation_dusts,
              acute_toxicity_inhalation_mists:
              x.sds_section2_ghs.acute_toxicity_inhalation_mists,
              skin_corrosion_irritation: x.sds_section2_ghs.skin_corrosion_irritation,
              serious_eye_damage_irritation:
              x.sds_section2_ghs.serious_eye_damage_irritation,
              respiratory_sensitization:
              x.sds_section2_ghs.respiratory_sensitization,
              skin_sensitization: x.sds_section2_ghs.skin_sensitization,
              germ_cell_mutagenicity: x.sds_section2_ghs.germ_cell_mutagenicity,
              carcinogenicity: x.sds_section2_ghs.carcinogenicity,
              aspiration_hazard: x.sds_section2_ghs.aspiration_hazard,
              hazardous_to_the_aquatic_environment_acute:
              x.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
              hazardous_to_the_aquatic_environment_long_term:
              x.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,
              hazardous_to_the_ozone_layer:
              x.sds_section2_ghs.hazardous_to_the_ozone_layer,
              created_at: x.sds_section2_ghs.created_at,
              updated_at: x.sds_section2_ghs.updated_at,
              deleted_at: x.sds_section2_ghs.deleted_at,
          },
          sds_section2_label: {
              id: x.sds_section2_label.id,
              sds_id: x.sds_section2_label.sds_id,
              sds_product_id: x.sds_section2_label.sds_product_id,
              bomb: x.sds_section2_label.bomb,
              fire: x.sds_section2_label.fire,
              fire_circle: x.sds_section2_label.fire_circle,
              gas: x.sds_section2_label.gas,
              corrosion: x.sds_section2_label.corrosion,
              toxic: x.sds_section2_label.toxic,
              exclamation: x.sds_section2_label.exclamation,
              health: x.sds_section2_label.health,
              environment: x.sds_section2_label.environment,
              signal_words: x.sds_section2_label.signal_words,
              created_at: x.sds_section2_label.created_at,
              updated_at: x.sds_section2_label.updated_at,
              deleted_at: x.sds_section2_label.deleted_at,
          },
          sds_section2_ghs_reproductive_toxicities:
              x.sds_section2_ghs_reproductive_toxicities.map((r) => {
              return {
                  text: r.text,
                  id: r.id,
                  sds_id: r.sds_id,
                  sds_product_id: r.sds_product_id,
                  created_at: r.created_at,
                  updated_at: r.updated_at,
                  deleted_at: r.deleted_at,
              };
              }),
          sds_section2_ghs_toxicity_single_exposures:
              x.sds_section2_ghs_toxicity_single_exposures.map((r) => {
              return {
                  text: r.text,
                  id: r.id,
                  sds_id: r.sds_id,
                  sds_product_id: r.sds_product_id,
                  created_at: r.created_at,
                  updated_at: r.updated_at,
                  deleted_at: r.deleted_at,
              };
              }),
          sds_section2_ghs_toxicity_repeated_exposures:
              x.sds_section2_ghs_toxicity_repeated_exposures.map((r) => {
              return {
                  text: r.text,
                  id: r.id,
                  sds_id: r.sds_id,
                  sds_product_id: r.sds_product_id,
                  created_at: r.created_at,
                  updated_at: r.updated_at,
                  deleted_at: r.deleted_at,
              };
              }
          ),
          sds_section3: {
              id: x.sds_section3.id,
              sds_id: x.sds_section3.sds_id,
              sds_product_id: x.sds_section3.sds_product_id,
              created_at: x.sds_section3.created_at,
              updated_at: x.sds_section3.updated_at,
              deleted_at: x.sds_section3.deleted_at,
              composition: x.sds_section3.composition,
              material_list: x.sds_section3.material_list.map((s3) => {
              return {
                  id: s3.id,
                  sds_id: s3.sds_id,
                  sds_section3_id: s3.sds_section3_id,
                  material_name: s3.material_name,
                  concentration: s3.concentration,
                  encs_number: s3.encs_number,
                  ishl_number: s3.ishl_number,
                  concentration_inequarity_sign_min: s3.concentration_inequarity_sign_min,
                  concentration_inequarity_sign_max: s3.concentration_inequarity_sign_max,
                  concentration_min: s3.concentration_min,
                  concentration_max: s3.concentration_max,
                  concentration_unit: s3.concentration_unit,
                  created_at: s3.created_at,
                  updated_at: s3.updated_at,
                  deleted_at: s3.deleted_at,
                  cas_list: s3.cas_list.map((cas) => {
                  return {
                      id: cas.id,
                      sds_id: cas.sds_id,
                      sds_section3_material_id: cas.sds_section3_material_id,
                      cas_number: cas.cas_number,
                      created_at: cas.created_at,
                      updated_at: cas.updated_at,
                      deleted_at: cas.deleted_at,
                  };
                  }),
              };
              }),
          },
          sds_section8_acgih_list: x.sds_section8_acgih_list.map((section8) => {
              return {
              id: section8.id,
              sds_id: section8.sds_id,
              sds_product_id: section8.sds_product_id,
              category: section8.category,
              concentration: section8.concentration,
              concentration_unit: section8.concentration_unit,
              concentration_note: section8.concentration_note,
              amount: section8.amount,
              amount_unit: section8.amount_unit,
              amount_note: section8.amount_note,
              other: section8.other,
              created_at: section8.created_at,
              updated_at: section8.updated_at,
              deleted_at: section8.deleted_at,
              material_list: section8.material_list.map((material) => {
                  return {
                  id: material.id,
                  sds_id: material.sds_id,
                  sds_section8_acgih_id: material.sds_section8_acgih_id,
                  material_name: material.material_name,
                  created_at: material.created_at,
                  updated_at: material.updated_at,
                  deleted_at: material.deleted_at,
                  cas_list: material.cas_list.map((cas) => {
                      return {
                      id: cas.id,
                      sds_id: cas.sds_id,
                      sds_section8_acgih_material_id:
                          cas.sds_section8_acgih_material_id,
                      cas_number: cas.cas_number,
                      created_at: cas.created_at,
                      updated_at: cas.updated_at,
                      deleted_at: cas.deleted_at,
                      };
                  }),
                  };
              }),
              };
          }),
          sds_section8_jsoh_list: x.sds_section8_jsoh_list.map((section8) => {
              return {
              id: section8.id,
              sds_id: section8.sds_id,
              sds_product_id: section8.sds_product_id,
              category_concentration: section8.category_concentration,
              category_dust: section8.category_dust,
              category_dust_respirable: section8.category_dust_respirable,
              concentration: section8.concentration,
              concentration_unit: section8.concentration_unit,
              concentration_note: section8.concentration_note,
              amount: section8.amount,
              amount_unit: section8.amount_unit,
              amount_note: section8.amount_note,
              other: section8.other,
              created_at: section8.created_at,
              updated_at: section8.updated_at,
              deleted_at: section8.deleted_at,
              material_list: section8.material_list.map((material) => {
                  return {
                  id: material.id,
                  sds_id: material.sds_id,
                  sds_section8_jsoh_id: material.sds_section8_jsoh_id,
                  material_name: material.material_name,
                  created_at: material.created_at,
                  updated_at: material.updated_at,
                  deleted_at: material.deleted_at,
                  cas_list: material.cas_list.map((cas) => {
                      return {
                      id: cas.id,
                      sds_id: cas.sds_id,
                      sds_section8_jsoh_material_id:
                          cas.sds_section8_jsoh_material_id,
                      cas_number: cas.cas_number,
                      created_at: cas.created_at,
                      updated_at: cas.updated_at,
                      deleted_at: cas.deleted_at,
                      };
                  }),
                  };
              }),
              };
          }),
          sds_section8_dnel_dmel_list: x.sds_section8_dnel_dmel_list.map(
              (section8) => {
              return {
                  id: section8.id,
                  sds_id: section8.sds_id,
                  sds_product_id: section8.sds_product_id,
                  category_user: section8.category_user,
                  category_term: section8.category_term,
                  category_dust_route: section8.category_dust_route,
                  category_measurement: section8.category_measurement,
                  concentration: section8.concentration,
                  concentration_unit: section8.concentration_unit,
                  concentration_note: section8.concentration_note,
                  amount: section8.amount,
                  amount_unit: section8.amount_unit,
                  amount_note: section8.amount_note,
                  other: section8.other,
                  created_at: section8.created_at,
                  updated_at: section8.updated_at,
                  deleted_at: section8.deleted_at,
                  material_list: section8.material_list.map((material) => {
                  return {
                      id: material.id,
                      sds_id: material.sds_id,
                      sds_section8_dnel_dmel_id: material.sds_section8_dnel_dmel_id,
                      material_name: material.material_name,
                      created_at: material.created_at,
                      updated_at: material.updated_at,
                      deleted_at: material.deleted_at,
                      cas_list: material.cas_list.map((cas) => {
                      return {
                          id: cas.id,
                          sds_id: cas.sds_id,
                          sds_section8_dnel_dmel_material_id:
                          cas.sds_section8_dnel_dmel_material_id,
                          cas_number: cas.cas_number,
                          created_at: cas.created_at,
                          updated_at: cas.updated_at,
                          deleted_at: cas.deleted_at,
                      };
                      }),
                  };
                  }),
              };
              }
          ),
          sds_section9_list: x.sds_section9_list.map((s9) => {
              return {
              id: s9.id,
              sds_id: s9.sds_id,
              sds_product_id: s9.sds_product_id,
              condition: s9.condition,
              flash_point: s9.flash_point,
              physical_condition: s9.physical_condition,
              form: s9.form,
              measurement_method: s9.measurement_method,
              created_at: s9.created_at,
              updated_at: s9.updated_at,
              deleted_at: s9.deleted_at,
              flash_point_list: s9.flash_point_list.map((f) => {
                  return {
                  id: f.id,
                  sds_id: f.sds_id,
                  sds_section9_id: f.sds_section9_id,
                  flash_point_min: f.flash_point_min,
                  flash_point_max: f.flash_point_max,
                  flash_point_inequarity_sign_min: f.flash_point_inequarity_sign_min,
                  flash_point_inequarity_sign_max: f.flash_point_inequarity_sign_max,
                  flash_point_unit: f.flash_point_unit,
                  flash_point: f.flash_point,
                  measurement_method: f.measurement_method,
                  note: f.note,
                  created_at: f.created_at,
                  updated_at: f.updated_at,
                  deleted_at: f.deleted_at,
                  };
              }),
              boiling_point_list: s9.boiling_point_list.map((f) => {
                  return {
                  id: f.id,
                  sds_id: f.sds_id,
                  sds_section9_id: f.sds_section9_id,
                  boiling_point_min: f.boiling_point_min,
                  boiling_point_max: f.boiling_point_max,
                  boiling_point_inequarity_sign_min: f.boiling_point_inequarity_sign_min,
                  boiling_point_inequarity_sign_max: f.boiling_point_inequarity_sign_max,
                  boiling_point_unit: f.boiling_point_unit,
                  boiling_point: f.boiling_point,
                  measurement_method: f.measurement_method,
                  note: f.note,
                  created_at: f.created_at,
                  updated_at: f.updated_at,
                  deleted_at: f.deleted_at,
                  };
              }),
              };
          }),
          sds_section15_list: x.sds_section15_list.map((section15) => {
              return {
              id: section15.id,
              sds_id: section15.sds_id,
              sds_product_id: section15.sds_product_id,
              law: section15.law,
              regulation1: section15.regulation1,
              regulation2: section15.regulation2,
              regulation3: section15.regulation3,
              regulation4: section15.regulation4,
              regulation5: section15.regulation5,
              applicable: section15.applicable,
              created_at: section15.created_at,
              updated_at: section15.updated_at,
              deleted_at: section15.deleted_at,
              material_list: section15.material_list.map((material) => {
                  return {
                  id: material.id,
                  sds_id: material.sds_id,
                  sds_section15_id: material.sds_section15_id,
                  material_name: material.material_name,
                  created_at: material.created_at,
                  updated_at: material.updated_at,
                  deleted_at: material.deleted_at,
                  cas_list: material.cas_list.map((cas) => {
                      return {
                      id: cas.id,
                      sds_id: cas.sds_id,
                      sds_section15_material_id: cas.sds_section15_material_id,
                      cas_number: cas.cas_number,
                      created_at: cas.created_at,
                      updated_at: cas.updated_at,
                      deleted_at: cas.deleted_at,
                      };
                  }),
                  };
              }),
              };
          }),
          };
      });
    }
  };

  const updateCompanySds = async (
    companyId: string,
    fileId: string,
    form: UpdateCompanySdsRequestBody,
): Promise<void> => {
    const res = await dispatchUpdateCompanySds(store, {
      companyId: companyId,
      fileId: fileId,
      form: form,
    });
  };

  const deleteCompanySdses = async (data: {
    companyId: string;
    form: {
        sds_uuid_list: string[];
    };
  }): Promise<void> => {
    await dispatchDeleteCompanySdses(store, data);
  };

  return {
    sds,
    sdses,
    total,
    pdfBlob,
    fetchCompanySds,
    fetchCompanySdses,
    fetchSdsPdf,
    fetchCompanySdsesCount,
    fetchCompanySdsesCountWithCondition,
    updateCompanySds,
    deleteCompanySdses,
  };
};
