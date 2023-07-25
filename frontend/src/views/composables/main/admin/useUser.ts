import { ref, reactive } from 'vue';
import { store } from '@/store/index';
import { FormItem } from '@/interfaces/lib/model';

import {
  dispatchAdminCreateUser,
  dispatchAdminUpdateUser,
  dispatchAdminDeleteUser,
  dispatchAdminGetUsers,
  dispatchAdminRegenerateActivationMail,
} from '@/store/main/actionsAdmin';

import {
  AdminCreateUserRequestBody,
  AdminUpdateUserRequestBody,
} from '@/interfaces/api/admin/user';
import { RoleId } from '@/lib/enum';

export interface User {
  uuid: string;
  firstName: string;
  lastName: string;
  middleName: string;
  email: string;
  companyId: string;
  roleId: number;
  phone: string;
  position: string;
  department: string;
  password: string;
  isActive: boolean;
  dialog: boolean;
  activationDialog: boolean;
  passwordComfirmation: string;
  company: {
    uuid: string;
    name: string;
  };
}
// eslint-disable-next-line @typescript-eslint/no-explicit-any
export const useUserComposable = (): any => {
  const dialog = ref<boolean>(false);
  const editUserDialog = ref<boolean>(false);
  const isValidForm = ref<boolean>(false);
  const isValidEditForm = ref<boolean>(false);
  const total = ref<number>(0);
  const page = ref<number>(1);
  const limit = ref<number>(50);
  const users = ref<Array<User>>([]);
  const newUser = reactive<User>({
    uuid: '',
    firstName: '',
    lastName: '',
    middleName: '',
    email: '',
    companyId: '',
    phone: '',
    position: '',
    department: '',
    roleId: RoleId.DEFAULT.value,
    password: '',
    passwordComfirmation: '',
    isActive: false,
    dialog: false,
    activationDialog: false,
    company: {
      uuid: '',
      name: '',
    },
  });
  const user = reactive<User>({
    uuid: '',
    firstName: '',
    lastName: '',
    middleName: '',
    email: '',
    companyId: '',
    phone: '',
    position: '',
    department: '',
    password: '',
    passwordComfirmation: '',
    roleId: RoleId.DEFAULT.value,
    isActive: false,
    dialog: false,
    activationDialog: false,
    company: {
      uuid: '',
      name: '',
    },
  });
  const companyList = ref<Array<FormItem>>([]);

  const openUserEditDialog = () => {
    editUserDialog.value = true;
  };

  const closeUserEditDialog = () => {
    editUserDialog.value = false;
  };

  const resetNewUserForm = () => {
    newUser.firstName = '';
    newUser.lastName = '';
    newUser.middleName = '';
    newUser.email = '';
    newUser.companyId = '';
    newUser.phone = '';
    newUser.position = '';
    newUser.department = '';
    newUser.password = '';
    newUser.passwordComfirmation = '';
    newUser.roleId = RoleId.DEFAULT.value;
    newUser.isActive = false;
  };

  const getUsers = async (): Promise<void> => {
    users.value.splice(0);

    const res = await dispatchAdminGetUsers(store, {
      page: page.value - 1,
      limit: limit.value,
    });
    if (res && res.data) {
      total.value = res.data.total;
      users.value = [
        ...res.data.users.map((x) => {
          return {
            uuid: x.uuid,
            firstName: x.first_name,
            lastName: x.last_name,
            middleName: x.middle_name,
            email: x.email,
            companyId: x.company_id,
            roleId: x.role_id,
            phone: x.phone,
            position: x.position,
            department: x.department,
            password: '',
            passwordComfirmation: '',
            dialog: false,
            activationDialog: false,
            isActive: x.is_active,
            company: {
              uuid: x.company.uuid,
              name: x.company.name,
            },
          };
        }),
      ];
    }
  };

  const regenerateActivationMail = async (data: {
    email: string;
  }): Promise<void> => {
    await dispatchAdminRegenerateActivationMail(store, data);
  };

  const createUser = async (): Promise<void> => {
    dialog.value = false;

    const form: AdminCreateUserRequestBody = {
      first_name: newUser.firstName,
      last_name: newUser.lastName,
      middle_name: newUser.middleName,
      email: newUser.email,
      company_id: newUser.companyId,
      role_id: newUser.roleId,
      phone: newUser.phone,
      position: newUser.position,
      department: newUser.department,
      password: newUser.password,
    };

    await dispatchAdminCreateUser(store, {
      payload: form,
    });

    resetNewUserForm();
  };

  const updateUser = async (): Promise<void> => {
    closeUserEditDialog();

    const form: AdminUpdateUserRequestBody = {
      first_name: user.firstName,
      last_name: user.lastName,
      middle_name: user.middleName,
      email: user.email,
      company_id: user.companyId,
      phone: user.phone,
      position: user.position,
      department: user.department,
      role_id: user.roleId,
    };

    await dispatchAdminUpdateUser(store, {
      userId: user.uuid,
      payload: form,
    });

    await getUsers();
  };

  const bindUser = (e: User): void => {
    user.uuid = e.uuid;
    user.firstName = e.firstName;
    user.lastName = e.lastName;
    user.middleName = e.middleName;
    user.email = e.email;
    user.companyId = e.companyId;
    user.roleId = e.roleId;
    user.dialog = e.dialog;
    user.phone = e.phone;
    user.position = e.position;
    user.department = e.department;
    user.isActive = e.isActive;
    user.company.uuid = e.company.uuid;
    user.company.name = e.company.name;
  };

  const deleteUser = async (userId: string): Promise<void> => {
    dialog.value = false;

    await dispatchAdminDeleteUser(store, { userId: userId });
  };

  return {
    dialog,
    editUserDialog,
    isValidForm,
    isValidEditForm,
    total,
    page,
    limit,
    newUser,
    user,
    users,
    companyList,
    openUserEditDialog,
    closeUserEditDialog,
    regenerateActivationMail,
    createUser,
    updateUser,
    bindUser,
    getUsers,
    deleteUser,
  };
};
