export interface DemoRequestBody {
  file: File;
}

export interface DemoResponseBody {
  data: Array<DemoResponseBodyUnit>;
}

export interface DemoResponseBodyUnit {
  bbox?: Array<number>;
  char_range?: Array<number>;
  label?: string;
  text?: string;
  section?: number;
}

export interface IndexAdminSds {
  total: number;
  sdses: Array<{
    id: number;
    uuid: string;
    name: string;
    data: Array<any>;
    company_name: string;
    note: string;
    status_id: number;
    timestamp: number;
    updated_by: string;
    file_id: string;
    company_id: string;
    published_at: string | null;
    revised_at: string | null;
    sds_section2_ghs: {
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
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    };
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
      sds_section3_list: Array<{
        id: number;
        material_name: string;
        concentration: string;
        encs_number: string;
        ishl_number: string;
        sds_id: string;
        sds_product_id: string;
        sds_section3_cas_list: Array<{
          id: number;
          cas_number: string;
          sds_id: string;
          sds_section3_id: string;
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
        sds_product_id: string;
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
        sds_product_id: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section1_manufacturer: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        sds_id: string;
        sds_product_id: string;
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
    assistant_logs: Array<{
      id: number;
      file_id: string;
      user_id: string;
      started_at: string | null;
      ended_at: string | null;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      user: {
        uuid: string;
        name: string;
        email: string;
      };
    }>;
  }>;
}

export interface UpdateAdminCompanySdsAssistantLogResponse {
  assistant_log: {
    id: number;
    file_id: string;
    user_id: string;
    started_at: string | null;
    ended_at: string | null;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    user: {
      uuid: string;
      name: string;
      email: string;
    };
  };
  sds: {
    id: number;
    uuid: string;
    name: string;
    data: Array<any>;
    company_name: string;
    note: string;
    status_id: number;
    timestamp: number;
    updated_by: string;
    file_id: string;
    company_id: string;
    published_at: string | null;
    revised_at: string | null;
    sds_section2_ghs: {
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
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    };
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
      sds_section3_list: Array<{
        id: number;
        material_name: string;
        concentration: string;
        encs_number: string;
        ishl_number: string;
        sds_id: string;
        sds_product_id: string;
        sds_section3_cas_list: Array<{
          id: number;
          cas_number: string;
          sds_id: string;
          sds_section3_id: string;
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
        sds_product_id: string;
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
        sds_product_id: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section1_manufacturer: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        sds_id: string;
        sds_product_id: string;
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
