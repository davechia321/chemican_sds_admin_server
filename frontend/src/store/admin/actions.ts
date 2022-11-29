import { api } from '@/api';
import { UserCreateResponse, UserUpdateResponse } from '@/interfaces/api/user';
import { getStoreAccessors } from 'typesafe-vuex';
import { ActionContext } from 'vuex';
import { dispatchCheckApiError } from '../main/actions';
import {
  commitAddNotification,
  commitRemoveNotification,
} from '../main/mutations';
import { State } from '../state';
import { commitSetUser, commitSetUsers } from './mutations';
import { AdminState } from './state';

type MainContext = ActionContext<AdminState, State>;

export const actions = {
  async actionGetUsers(context: MainContext) {
    try {
      const response = await api.getUsers(context.rootState.main.token);
      if (response) {
        commitSetUsers(context, response.data);
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionUpdateUser(
    context: MainContext,
    payload: { uuid: string; user: UserUpdateResponse }
  ) {
    try {
      const loadingNotification = { content: 'saving', showProgress: true };
      commitAddNotification(context, loadingNotification);
      const response = (
        await Promise.all([
          api.updateUser(
            context.rootState.main.token,
            payload.uuid,
            payload.user
          ),
          await new Promise((resolve, reject) =>
            // @ts-ignore
            setTimeout(() => resolve(), 500)
          ),
        ])
      )[0];
      commitSetUser(context, {
        uuid: response.data.uuid,
        name: response.data.name,
        email: response.data.email,
        company_id: response.data.company_id,
        is_active: response.data.is_active,
        is_superuser: response.data.is_superuser,
        role_id: response.data.role_id,
      });
      commitRemoveNotification(context, loadingNotification);
      commitAddNotification(context, {
        content: 'User successfully updated',
        color: 'success',
      });
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionCreateUser(context: MainContext, payload: UserCreateResponse) {
    try {
      const loadingNotification = { content: 'saving', showProgress: true };
      commitAddNotification(context, loadingNotification);
      const response = (
        await Promise.all([
          api.createUser(context.rootState.main.token, payload),
          await new Promise((resolve, reject) =>
            // @ts-ignore
            setTimeout(() => resolve(), 500)
          ),
        ])
      )[0];
      commitSetUser(context, {
        uuid: response.data.uuid,
        name: response.data.name,
        email: response.data.email,
        company_id: response.data.company_id,
        is_active: response.data.is_active,
        is_superuser: response.data.is_superuser,
        role_id: response.data.role_id,
      });
      commitRemoveNotification(context, loadingNotification);
      commitAddNotification(context, {
        content: 'User successfully created',
        color: 'success',
      });
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
};

const { dispatch } = getStoreAccessors<AdminState, State>('');

export const dispatchCreateUser = dispatch(actions.actionCreateUser);
export const dispatchGetUsers = dispatch(actions.actionGetUsers);
export const dispatchUpdateUser = dispatch(actions.actionUpdateUser);
