import { ref, reactive } from 'vue';
import { store } from '@/store/index';
import { FormItem } from '@/interfaces/lib/model';

import {
  dispatchAdminGetCompanies,
  dispatchAdminCreateCompany,
} from '@/store/main/actionsAdmin';

import {
  AdminGetCompaniesResponseUnit,
  AdminCreateCompanyRequestBody,
} from '@/interfaces/api/admin/company';
import { PlanId } from '@/lib/enum';

export interface CompanyForm {
  email: string;
  firstName: string;
  lastName: string;
  middleName: string;
  companyName: string;
  department: string;
  position: string;
  phone: string;
  password: string;
  passwordComfirmation: string;
  planId: number;
}

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export const useCompanyComposable = (): any => {
  const createCompanyDialog = ref<boolean>(false);
  const isValidCompanyForm = ref<boolean>(false);
  const newCompany = reactive<CompanyForm>({
    email: '',
    firstName: '',
    lastName: '',
    middleName: '',
    companyName: '',
    password: '',
    department: '',
    position: '',
    phone: '',
    planId: PlanId.FREE.value,
    passwordComfirmation: '',
  });
  const companyList = ref<Array<FormItem>>([]);

  const closeCompanyCreateDialog = () => {
    createCompanyDialog.value = false;
  };

  const resetCompanyForm = () => {
    newCompany.email = '';
    newCompany.firstName = '';
    newCompany.lastName = '';
    newCompany.middleName = '';
    newCompany.companyName = '';
    newCompany.department = '';
    newCompany.position = '';
    newCompany.phone = '';
    newCompany.password = '';
    newCompany.passwordComfirmation = '';
    newCompany.planId = PlanId.FREE.value;
  };

  const getCompanies = async (): Promise<void> => {
    companyList.value.splice(0);

    const res = await dispatchAdminGetCompanies(store);
    if (res && res.data) {
      companyList.value = [
        ...res.data.map((x: AdminGetCompaniesResponseUnit) => {
          return {
            value: x.uuid,
            text: x.name,
          };
        }),
      ];
    }
  };

  const createCompany = async (): Promise<void> => {
    closeCompanyCreateDialog();

    const form: AdminCreateCompanyRequestBody = {
      first_name: newCompany.firstName,
      last_name: newCompany.lastName,
      middle_name: newCompany.middleName,
      email: newCompany.email,
      password: newCompany.password,
      company_name: newCompany.companyName,
      plan_id: newCompany.planId,
      department: newCompany.department,
      position: newCompany.position,
      phone: newCompany.phone,
    };

    await dispatchAdminCreateCompany(store, form);
    resetCompanyForm();
  };

  return {
    createCompanyDialog,
    isValidCompanyForm,
    companyList,
    newCompany,
    closeCompanyCreateDialog,
    createCompany,
    getCompanies,
  };
};
