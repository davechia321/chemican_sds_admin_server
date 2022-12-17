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
