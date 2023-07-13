export interface CreateAdminSdsProductResponse {
  id: number;
  name: string;
  sds_id: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  sds_section2_ghs: {
    id: number;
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
  sds_section2_ghs_reproductive_toxicities: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    text: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section2_ghs_toxicity_single_exposures: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    text: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section2_ghs_toxicity_repeated_exposures: Array<{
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
    sds_id: string;
    sds_product_id: number;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    sds_section3_cas_list: Array<{
      id: number;
      cas_number: string;
      sds_id: string;
      sds_section3_id: number;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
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
    sds_id: string;
    sds_product_id: number;
    email: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section1_manufacturers: Array<{
    id: number;
    name: string;
    address: string;
    phone: string;
    sds_id: string;
    sds_product_id: number;
    email: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section8_acgih_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category: string;
    ppm: string;
    amount: string;
    other: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_acgih_id: number;
      material_name: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_acgih_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
    }>;
  }>;
  sds_section8_jsoh_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category_concentration: string;
    category_dust: string;
    category_dust_respirable: string;
    ppm: string;
    amount: string;
    other: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_jsoh_id: number;
      material_name: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_jsoh_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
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
    ppm: string;
    amount: string;
    other: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_dnel_dmel_id: number;
      material_name: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_dnel_dmel_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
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
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section15_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
    }>;
  }>;
}

export interface CreateAdminSdsSection1ManufacturerResponse {
  id: number;
  name: string;
  address: string;
  phone: string;
  sds_id: string;
  sds_product_id: number;
  email: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CreateAdminSdsSection1ImporterResponse {
  id: number;
  name: string;
  address: string;
  phone: string;
  sds_id: string;
  sds_product_id: number;
  email: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CreateAdminSdsGhsReproductiveToxicityResponse {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CreateAdminSdsGhsRepeatedExposureResponse {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CreateAdminSdsGhsSingleExposureResponse {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CreateAdminSdsSection3Response {
  id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  sds_id: string;
  sds_product_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  sds_section3_cas_list: Array<{
    id: number;
    cas_number: string;
    sds_id: string;
    sds_section3_id: number;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
}

export interface CreateAdminSdsSection3CasResponse {
  id: number;
  cas_number: string;
  sds_id: string;
  sds_section3_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CreateAdminSdsSection8Response {
  id: number;
  sds_id: string;
  skin_protection: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CreateAdminSdsSection9Response {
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
}

export interface CreateAdminSdsSection8ACGIHResponse {
  id: number;
  sds_id: string;
  sds_product_id: number;
  category: string;
  ppm: string;
  amount: string;
  other: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  material_list: Array<{
    id: number;
    sds_id: string;
    sds_section8_acgih_id: number;
    material_name: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    cas_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_acgih_material_id: number;
      cas_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
  }>;
}

export interface CreateAdminSdsSection8ACGIHMaterialResponse {
  id: number;
  sds_id: string;
  sds_section8_acgih_id: number;
  material_name: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  cas_list: Array<{
    id: number;
    sds_id: string;
    sds_section8_acgih_material_id: number;
    cas_number: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
}

export interface CreateAdminSdsSection8ACGIHCasResponse {
  id: number;
  sds_id: string;
  sds_section8_acgih_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CreateAdminSdsSection8JSOHResponse {
  id: number;
  sds_id: string;
  sds_product_id: number;
  category_concentration: string;
  category_dust: string;
  category_dust_respirable: string;
  ppm: string;
  amount: string;
  other: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  material_list: Array<{
    id: number;
    sds_id: string;
    sds_section8_jsoh_id: number;
    material_name: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    cas_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_jsoh_material_id: number;
      cas_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
  }>;
}

export interface CreateAdminSdsSection8JSOHMaterialResponse {
  id: number;
  sds_id: string;
  sds_section8_jsoh_id: number;
  material_name: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  cas_list: Array<{
    id: number;
    sds_id: string;
    sds_section8_jsoh_material_id: number;
    cas_number: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
}

export interface CreateAdminSdsSection8JSOHCasResponse {
  id: number;
  sds_id: string;
  sds_section8_jsoh_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CreateAdminSdsSection8DNELDMELResponse {
  id: number;
  sds_id: string;
  sds_product_id: number;
  category_user: string;
  category_term: string;
  category_dust_route: string;
  category_measurement: string;
  ppm: string;
  amount: string;
  other: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  material_list: Array<{
    id: number;
    sds_id: string;
    sds_section8_dnel_dmel_id: number;
    material_name: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    cas_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_dnel_dmel_material_id: number;
      cas_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
  }>;
}

export interface CreateAdminSdsSection8DNELDMELMaterialResponse {
  id: number;
  sds_id: string;
  sds_section8_dnel_dmel_id: number;
  material_name: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  cas_list: Array<{
    id: number;
    sds_id: string;
    sds_section8_dnel_dmel_material_id: number;
    cas_number: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
}

export interface CreateAdminSdsSection8DNELDMELCasResponse {
  id: number;
  sds_id: string;
  sds_section8_dnel_dmel_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CreateAdminSdsSection15Response {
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
}

export interface CreateAdminSdsSection15MaterialResponse {
  id: number;
  sds_id: string;
  sds_section15_id: number;
  material_name: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  cas_list: Array<{
    id: number;
    sds_id: string;
    sds_section15_material_id: number;
    cas_number: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
}

export interface CreateAdminSdsSection15CasResponse {
  id: number;
  sds_id: string;
  sds_section15_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}
