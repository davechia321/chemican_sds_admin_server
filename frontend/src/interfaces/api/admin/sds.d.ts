export interface IndexAdminSds {
  total: number;
  sdses: Array<{
    id: number;
    uuid: string;
    name: string;
    note: string;
    status_id: number;
    timestamp: number;
    updated_by: string;
    company_id: string;
    published_at: string | null;
    revised_at: string | null;
    sds_section8_list: Array<{
      id: number;
      sds_id: string;
      skin_protection: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section14: {
      id: number;
      sds_id: string;
      un_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    };
    sds_products: Array<{
      id: number;
      name: string;
      sds_id: string;
      sds_section2_ghs: {
        id: number;
        sds_id: string;
        sds_product_id: number;
        explosives: string;
        flammableGases: string;
        aerosols: string;
        oxidizingGases: string;
        gasesUnderPressure: string;
        flammableLiquids: string;
        flammableSolids: string;
        selfReactive: string;
        pyrophoricLiquids: string;
        pyrophoricSolids: string;
        selfHeating: string;
        substancesAndMixtures: string;
        oxidizingLiquids: string;
        oxidizingSolids: string;
        organicPeroxides: string;
        corrosiveToMetals: string;
        desensitizedExplosives: string;
        acuteToxicityOral: string;
        acuteToxicityDermal: string;
        acuteToxicityInhalationGases: string;
        acuteToxicityInhalationVapours: string;
        acuteToxicityInhalationDusts: string;
        acuteToxicityInhalationMists: string;
        skinCorrosionIrritation: string;
        seriousEyeDamageIrritation: string;
        respiratorySensitization: string;
        skinSensitization: string;
        germCellMutagenicity: string;
        carcinogenicity: string;
        aspirationHazard: string;
        hazardousToTheAquaticEnvironmentAcute: string;
        hazardousToTheAquaticEnvironmentLongTerm: string;
        hazardousToTheOzoneLayer: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      };
      sds_section2_label: {
        id: number;
        sds_id: string;
        sds_product_id: number;
        bomb: boolean;
        fire: boolean;
        fire_circle: boolean;
        gas: boolean;
        toxic: boolean;
        corrosion: boolean;
        exclamation: boolean;
        health: boolean;
        environment: boolean;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      };
      sds_section2_ghs_reproductive_toxicities: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        text: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section2_ghs_toxicity_single_exposure: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        text: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section2_ghs_toxicity_repeated_exposure: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        text: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section3_list: Array<{
        id: number;
        material_name: string;
        concentration: string;
        encs_number: string;
        ishl_number: string;
        concentration_inequarity_sign_min: string;
        concentration_inequarity_sign_max: string;
        concentration_unit: string;
        concentration_min: number | null;
        concentration_max: number | null;
        sds_id: string;
        sds_product_id: number;
        sds_section3_cas_list: Array<{
          id: number;
          cas_number: string;
          sds_id: string;
          sds_section3_id: number;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section9_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        condition: string;
        flash_point: string;
        physical_condition: string;
        form: string;
        measurement_method: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section1_importers: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        email: string;
        sds_id: string;
        sds_product_id: number;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section1_manufacturer: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        email: string;
        sds_id: string;
        sds_product_id: number;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section8_acgih_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category: string;
        ppm: number;
        amount: number;
        other: string;
        concentration_unit: string;
        amount_unit: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_acgih_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_acgih_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section8_jsoh_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category_concentration: string;
        category_dust: string;
        category_dust_respirable: string;
        ppm: number;
        amount: number;
        other: string;
        concentration_unit: string;
        amount_unit: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_jsoh_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_jsoh_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section8_dnel_dmel_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category_user: string;
        category_term: string;
        category_dust_route: string;
        category_measurement: string;
        ppm: number;
        amount: number;
        other: string;
        concentration_unit: string;
        amount_unit: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_dnel_dmel_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_dnel_dmel_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section15_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        law: string;
        regulation1: string;
        regulation2: string;
        regulation3: string;
        regulation4: string;
        regulation5: string;
        applicable: boolean;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section15_id: string;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section15_material_id: string;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    deleted_at: string | null;
    updated_at: string;
    sds_type: {
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      id: number;
      sds_id: string;
      language_id: number;
      is_embedded: boolean;
      fee: number;
    };
    assistant_logs: Array<{
      id: number;
      sds_id: string;
      user_id: string;
      started_at: string | null;
      ended_at: string | null;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      user: {
        uuid: string;
        first_name: string;
        last_name: string;
        middle_name: string;
        email: string;
      };
    }>;
  }>;
}

export interface UpdateAdminSdsAssistantLogResponse {
  assistant_log: {
    id: number;
    sds_id: string;
    user_id: string;
    started_at: string | null;
    ended_at: string | null;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    user: {
      uuid: string;
      first_name: string;
      last_name: string;
      middle_name: string;
      email: string;
    };
  };
  sds: {
    id: number;
    uuid: string;
    name: string;
    note: string;
    status_id: number;
    timestamp: number;
    updated_by: string;
    company_id: string;
    published_at: string | null;
    revised_at: string | null;
    sds_section2_ghs_reproductive_toxicities: Array<{
      id: number;
      sds_id: string;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_single_exposure: Array<{
      id: number;
      sds_id: string;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_repeated_exposure: Array<{
      id: number;
      sds_id: string;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section8_list: Array<{
      id: number;
      sds_id: string;
      skin_protection: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section14: {
      id: number;
      sds_id: string;
      un_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    };
    sds_products: Array<{
      id: number;
      name: string;
      sds_id: string;
      sds_section2_label: {
        id: number;
        sds_id: string;
        bomb: boolean;
        fire: boolean;
        fire_circle: boolean;
        gas: boolean;
        toxic: boolean;
        corrosion: boolean;
        exclamation: boolean;
        health: boolean;
        environment: boolean;
        signal_words: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      };
      sds_section2_ghs: {
        sds_id: string;
        sds_product_id: number;
        explosives: string;
        flammable_gases: string;
        aerosols: string;
        oxidizing_gases: string;
        gases_under_pressure: string;
        flammable_liquids: string;
        flammable_solids: string;
        self_reactive: string;
        pyrophoric_liquids: string;
        pyrophoric_solids: string;
        self_heating: string;
        substances_and_mixtures: string;
        oxidizing_liquids: string;
        oxidizing_solids: string;
        organic_peroxides: string;
        corrosive_to_metals: string;
        desensitized_explosives: string;
        acute_toxicity_oral: string;
        acute_toxicity_dermal: string;
        acute_toxicity_inhalation_gases: string;
        acute_toxicity_inhalation_vapours: string;
        acute_toxicity_inhalation_dusts: string;
        acute_toxicity_inhalation_mists: string;
        skin_corrosion_irritation: string;
        serious_eye_damage_irritation: string;
        respiratory_sensitization: string;
        skin_sensitization: string;
        germ_cell_mutagenicity: string;
        carcinogenicity: string;
        aspiration_hazard: string;
        hazardous_to_the_aquatic_environment_acute: string;
        hazardous_to_the_aquatic_environment_long_term: string;
        hazardous_to_the_ozone_layer: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      };
      sds_section3_list: Array<{
        id: number;
        material_name: string;
        concentration: string;
        encs_number: string;
        ishl_number: string;
        concentration_inequarity_sign_min: string;
        concentration_inequarity_sign_max: string;
        concentration_unit: string;
        concentration_min: number | null;
        concentration_max: number | null;
        sds_id: string;
        sds_product_id: number;
        sds_section3_cas_list: Array<{
          id: number;
          cas_number: string;
          sds_id: string;
          sds_section3_id: number;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section9_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        condition: string;
        flash_point: string;
        physical_condition: string;
        form: string;
        measurement_method: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section8_acgih_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category: string;
        ppm: number;
        amount: number;
        other: string;
        concentration_unit: string;
        amount_unit: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_acgih_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_acgih_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section8_jsoh_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category_concentration: string;
        category_dust: string;
        category_dust_respirable: string;
        ppm: number;
        amount: number;
        other: string;
        concentration_unit: string;
        amount_unit: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_jsoh_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_jsoh_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section8_dnel_dmel_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category_user: string;
        category_term: string;
        category_dust_route: string;
        category_measurement: string;
        ppm: number;
        amount: number;
        other: string;
        concentration_unit: string;
        amount_unit: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_dnel_dmel_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_dnel_dmel_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section15_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        law: string;
        regulation1: string;
        regulation2: string;
        regulation3: string;
        regulation4: string;
        regulation5: string;
        applicable: boolean;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section15_id: number;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section15_material_id: number;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section1_importers: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        email: string;
        sds_id: string;
        sds_product_id: number;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section1_manufacturer: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        email: string;
        sds_id: string;
        sds_product_id: number;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    deleted_at: string | null;
    updated_at: string;
  };
}

export interface AdminUpdateSdsRequestBody {
  name: string;
  note: string;
  status_id: number;
  published_at: string | null;
  revised_at: string | null;
  updated_by: string;
  deleted_at: string | null;
  sds_section8_list: Array<{
    id: number;
    skin_protection: string;
    deleted_at: string | null;
  }>;
  sds_section14: {
    id: number;
    un_number: string;
  };
  products: Array<{
    id: number;
    name: string;
    deleted_at: string | null;
    importers: Array<{
      id: number;
      sds_product_id: number;
      name: string;
      phone: string;
      address: string;
      deleted_at: string | null;
    }>;
    manufacturers: Array<{
      id: number;
      sds_product_id: number;
      name: string;
      phone: string;
      address: string;
      deleted_at: string | null;
    }>;
    sds_section2_label: {
      id: number;
      sds_product_id: number;
      bomb: boolean;
      fire: boolean;
      fire_circle: boolean;
      gas: boolean;
      corrosion: boolean;
      toxic: boolean;
      exclamation: boolean;
      health: boolean;
      environment: boolean;
      signal_words: string;
      deleted_at: string | null;
    };
    sds_section2_ghs: {
      id: number;
      sds_product_id: number;
      explosives: string;
      flammable_gases: string;
      aerosols: string;
      oxidizing_gases: string;
      gases_under_pressure: string;
      flammable_liquids: string;
      flammable_solids: string;
      self_reactive: string;
      pyrophoric_liquids: string;
      pyrophoric_solids: string;
      self_heating: string;
      substances_and_mixtures: string;
      oxidizing_liquids: string;
      oxidizing_solids: string;
      organic_peroxides: string;
      corrosive_to_metals: string;
      desensitized_explosives: string;
      acute_toxicity_oral: string;
      acute_toxicity_dermal: string;
      acute_toxicity_inhalation_gases: string;
      acute_toxicity_inhalation_vapours: string;
      acute_toxicity_inhalation_dusts: string;
      acute_toxicity_inhalation_mists: string;
      skin_corrosion_irritation: string;
      serious_eye_damage_irritation: string;
      respiratory_sensitization: string;
      skin_sensitization: string;
      germ_cell_mutagenicity: string;
      carcinogenicity: string;
      aspiration_hazard: string;
      hazardous_to_the_aquatic_environment_acute: string;
      hazardous_to_the_aquatic_environment_long_term: string;
      hazardous_to_the_ozone_layer: string;
      deleted_at: string | null;
    };
    sds_section2_ghs_reproductive_toxicities: Array<{
      id: number;
      sds_product_id: number;
      text: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_single_exposures: Array<{
      id: number;
      sds_product_id: number;
      text: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_repeated_exposures: Array<{
      id: number;
      sds_product_id: number;
      text: string;
      deleted_at: string | null;
    }>;
    sds_section3_list: Array<{
      id: number;
      sds_product_id: number;
      material_name: string;
      concentration: string;
      encs_number: string;
      ishl_number: string;
      concentration_inequarity_sign_min: string;
      concentration_inequarity_sign_max: string;
      concentration_unit: string;
      concentration_min: number | null;
      concentration_max: number | null;
      deleted_at: string | null;
      sds_section3_cas_list: Array<{
        id: number;
        sds_section3_id: number;
        cas_number: string;
        deleted_at: string | null;
      }>;
    }>;
    sds_section8_acgih_list: Array<{
      id: number;
      sds_product_id: number;
      category: string;
      ppm: number;
      amount: number;
      other: string;
      concentration_unit: string;
      amount_unit: string;
      deleted_at: string | null;
      material_list: Array<{
        id: number;
        sds_section8_acgih_id: number;
        material_name: string;
        deleted_at: string | null;
        cas_list: Array<{
          id: number;
          sds_section8_acgih_material_id: number;
          cas_number: string;
          deleted_at: string | null;
        }>;
      }>;
    }>;
    sds_section8_jsoh_list: Array<{
      id: number;
      sds_product_id: number;
      category_concentration: string;
      category_dust: string;
      category_dust_respirable: string;
      ppm: number;
      amount: number;
      concentration_unit: string;
      amount_unit: string;
      other: string;
      deleted_at: string | null;
      material_list: Array<{
        id: number;
        sds_section8_jsoh_id: number;
        material_name: string;
        deleted_at: string | null;
        cas_list: Array<{
          id: number;
          sds_section8_jsoh_material_id: number;
          cas_number: string;
          deleted_at: string | null;
        }>;
      }>;
    }>;
    sds_section8_dnel_dmel_list: Array<{
      id: number;
      sds_product_id: number;
      category_user: string;
      category_term: string;
      category_dust_route: string;
      category_measurement: string;
      ppm: number;
      amount: number;
      other: string;
      concentration_unit: string;
      amount_unit: string;
      deleted_at: string | null;
      material_list: Array<{
        id: number;
        sds_section8_dnel_dmel_id: number;
        material_name: string;
        deleted_at: string | null;
        cas_list: Array<{
          id: number;
          sds_section8_dnel_dmel_material_id: number;
          cas_number: string;
          deleted_at: string | null;
        }>;
      }>;
    }>;
    sds_section9_list: Array<{
      id: number;
      sds_product_id: number;
      condition: string;
      flash_point: string;
      physical_condition: string;
      form: string;
      measurement_method: string;
      deleted_at: string | null;
    }>;
    sds_section15_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      law: string;
      regulation1: string;
      regulation2: string;
      regulation3: string;
      regulation4: string;
      regulation5: string;
      applicable: boolean;
      deleted_at: string | null;
      material_list: Array<{
        id: number;
        sds_section15_id: number;
        material_name: string;
        deleted_at: string | null;
        cas_list: Array<{
          id: number;
          sds_section15_material_id: number;
          cas_number: string;
          deleted_at: string | null;
        }>;
      }>;
    }>;
  }>;
}

export interface AdminUpdateSdsResponse {
  sds: {
    id: number;
    uuid: string;
    name: string;
    note: string;
    status_id: number;
    timestamp: number;
    updated_by: string;
    sds_id: string;
    company_id: string;
    published_at: string | null;
    revised_at: string | null;
    sds_section2_ghs_reproductive_toxicities: Array<{
      id: number;
      sds_id: string;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_single_exposure: Array<{
      id: number;
      sds_id: string;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_repeated_exposure: Array<{
      id: number;
      sds_id: string;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section8_list: Array<{
      id: number;
      sds_id: string;
      skin_protection: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section14: {
      id: number;
      sds_id: string;
      un_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    };
    sds_products: Array<{
      id: number;
      name: string;
      sds_id: string;
      sds_section2_ghs: {
        id: number;
        sds_id: string;
        sds_product_id: number;
        explosives: string;
        flammableGases: string;
        aerosols: string;
        oxidizingGases: string;
        gasesUnderPressure: string;
        flammableLiquids: string;
        flammableSolids: string;
        selfReactive: string;
        pyrophoricLiquids: string;
        pyrophoricSolids: string;
        selfHeating: string;
        substancesAndMixtures: string;
        oxidizingLiquids: string;
        oxidizingSolids: string;
        organicPeroxides: string;
        corrosiveToMetals: string;
        desensitizedExplosives: string;
        acuteToxicityOral: string;
        acuteToxicityDermal: string;
        acuteToxicityInhalationGases: string;
        acuteToxicityInhalationVapours: string;
        acuteToxicityInhalationDusts: string;
        acuteToxicityInhalationMists: string;
        skinCorrosionIrritation: string;
        seriousEyeDamageIrritation: string;
        respiratorySensitization: string;
        skinSensitization: string;
        germCellMutagenicity: string;
        carcinogenicity: string;
        aspirationHazard: string;
        hazardousToTheAquaticEnvironmentAcute: string;
        hazardousToTheAquaticEnvironmentLongTerm: string;
        hazardousToTheOzoneLayer: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      };
      sds_section2_label: {
        id: number;
        sds_id: string;
        sds_product_id: number;
        bomb: boolean;
        fire: boolean;
        fire_circle: boolean;
        gas: boolean;
        toxic: boolean;
        corrosion: boolean;
        exclamation: boolean;
        health: boolean;
        environment: boolean;
        signal_words: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      };
      sds_section3_list: Array<{
        id: number;
        material_name: string;
        concentration: string;
        encs_number: string;
        ishl_number: string;
        concentration_inequarity_sign_min: string;
        concentration_inequarity_sign_max: string;
        concentration_unit: string;
        concentration_min: number | null;
        concentration_max: number | null;
        sds_id: string;
        sds_product_id: number;
        sds_section3_cas_list: Array<{
          id: number;
          cas_number: string;
          sds_id: string;
          sds_section3_id: number;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section9_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        condition: string;
        flash_point: string;
        physical_condition: string;
        form: string;
        measurement_method: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section8_acgih_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category: string;
        ppm: number;
        amount: number;
        other: string;
        concentration_unit: string;
        amount_unit: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_acgih_id: string;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_acgih_material_id: string;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section8_jsoh_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category_concentration: string;
        category_dust: string;
        category_dust_respirable: string;
        ppm: number;
        amount: number;
        other: string;
        concentration_unit: string;
        amount_unit: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_jsoh_id: string;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_jsoh_material_id: string;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section8_dnel_dmel_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        category_user: string;
        category_term: string;
        category_dust_route: string;
        category_measurement: string;
        ppm: number;
        amount: number;
        other: string;
        concentration_unit: string;
        amount_unit: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section8_dnel_dmel_id: string;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section8_dnel_dmel_material_id: string;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section15_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: number;
        law: string;
        regulation1: string;
        regulation2: string;
        regulation3: string;
        regulation4: string;
        regulation5: string;
        applicable: boolean;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
        material_list: Array<{
          id: number;
          sds_id: string;
          sds_section15_id: string;
          material_name: string;
          cas_list: Array<{
            id: number;
            sds_id: string;
            sds_section15_material_id: string;
            cas_number: string;
            created_at: string;
            updated_at: string;
            deleted_at: string | null;
          }>;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
      }>;
      sds_section1_importers: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        email: string;
        sds_id: string;
        sds_product_id: number;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section1_manufacturer: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        email: string;
        sds_id: string;
        sds_product_id: number;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    deleted_at: string | null;
    updated_at: string;
  };
}

export interface UpdateAdminSdsSection8RequestBody {
  file: File;
}

export interface DeleteSdsesRequestBody {
  sds_uuid_list: Array<string>;
}
