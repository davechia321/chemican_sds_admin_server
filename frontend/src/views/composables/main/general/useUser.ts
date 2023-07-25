import { ref, reactive } from 'vue';

import { store } from '@/store/index';
import { readCompany } from '@/store/main/getters';
import {
  dispatchGetUserProfile,
  dispatchUpdateUserProfile,
  dispatchCreateCompanyUser,
  dispatchDeleteCompanyUser,
  dispatchGetCompanyUser,
  dispatchRegenerateActivationMail,
} from '@/store/main/actionsMain';
import { readUserProfile } from '@/store/main/getters';

export interface User {
  firstName: string;
  lastName: string;
  middleName: string;
  email: string;
  department: string;
  position: string;
  phone: string;
  createdAt: string;
  dialog: boolean;
  activationDialog: boolean;
  isActive: boolean;
}

export interface CompanyUserFormData {
  email: string;
  firstName: string;
  lastName: string;
  middleName: string;
  department: string;
  position: string;
  phone: string;
}

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export const useUserComposable = (): any => {
  const dialog = ref<boolean>(false);
  const isValidForm = ref<boolean>(false);
  const isLoading = ref<boolean>(false);
  const user = { ...readUserProfile(store) };
  const newUserForm = reactive<CompanyUserFormData>({
    firstName: '',
    lastName: '',
    middleName: '',
    email: '',
    department: '',
    position: '',
    phone: '',
  });
  const users = ref<Array<User>>([]);

  const resetForm = (): void => {
    newUserForm.firstName = '';
    newUserForm.lastName = '';
    newUserForm.middleName = '';
    newUserForm.email = '';
    newUserForm.department = '';
    newUserForm.position = '';
    newUserForm.phone = '';
  };

  const getCompanyUser = async (): Promise<void> => {
    users.value.splice(0);

    const response = await dispatchGetCompanyUser(store, {
      companyId: readCompany(store)['uuid'],
    });
    if (response) {
      users.value.push(
        ...response.data.map((x) => {
          return {
            firstName: x.first_name,
            lastName: x.last_name,
            middleName: x.middle_name,
            email: x.email,
            department: x.department,
            position: x.position,
            phone: x.phone,
            createdAt: x.created_at,
            isActive: x.is_active,
            dialog: false,
            activactionDialog: false,
          };
        })
      );
    }
  };

  const regenerateActivationMail = async (data: {
    email: string;
  }): Promise<void> => {
    await dispatchRegenerateActivationMail(store, data);
  };

  const createCompanyUser = async (): Promise<void> => {
    dialog.value = false;

    await dispatchCreateCompanyUser(store, {
      payload: {
        first_name: newUserForm.firstName,
        last_name: newUserForm.lastName,
        middle_name: newUserForm.middleName,
        email: newUserForm.email,
        department: newUserForm.department,
        position: newUserForm.position,
        phone: newUserForm.phone,
      },
      companyId: readCompany(store)['uuid'],
    });
    await getCompanyUser();
    resetForm();
  };

  const deleteCompanyUser = async (email: string): Promise<void> => {
    dialog.value = false;

    await dispatchDeleteCompanyUser(store, {
      companyId: readCompany(store)['uuid'],
      email: email,
    });
    await getCompanyUser();
  };

  const updateUser = async (): Promise<void> => {
    isLoading.value = true;
    try {
      await dispatchUpdateUserProfile(store, user);
      await dispatchGetUserProfile(store);
    } catch (e) {
      console.log(e);
    } finally {
      isLoading.value = false;
    }
  };

  return {
    dialog,
    isValidForm,
    isLoading,
    user,
    users,
    newUserForm,
    resetForm,
    getCompanyUser,
    regenerateActivationMail,
    createCompanyUser,
    updateUser,
    deleteCompanyUser,
  };
};
