import { RoleId } from '@/lib/enum';
import { getStoreAccessors } from 'typesafe-vuex';
import { State } from '../state';
import { MainState } from './state';

export const getters = {
  hasAdminAccess: (state: MainState) => {
    return (
      state.userProfile &&
      state.userProfile.role_id == RoleId.ADMIN.value &&
      state.userProfile.is_active
    );
  },
  loginError: (state: MainState) => state.logInError,
  dashboardShowDrawer: (state: MainState) => state.dashboardShowDrawer,
  dashboardMiniDrawer: (state: MainState) => state.dashboardMiniDrawer,
  userProfile: (state: MainState) => state.userProfile,
  company: (state: MainState) => state.company,
  paymentMethods: (state: MainState) => state.paymentMethods,
  token: (state: MainState) => state.token,
  isLoggedIn: (state: MainState) => state.isLoggedIn,
  firstNotification: (state: MainState) =>
  state.notifications.length > 0 && state.notifications[0],
  isAdmin: (state: MainState): boolean => state.userProfile?.role_id == RoleId.ADMIN.value,
  isManagerAndMore: (state: MainState): boolean => state.userProfile?.role_id >= RoleId.MANAGER.value,
  isSupervisorAndMore: (state: MainState): boolean => state.userProfile?.role_id >= RoleId.SUPERVISOR.value,
  isAssistantAndMore: (state: MainState): boolean => state.userProfile?.role_id >= RoleId.ASSISTANT.value,
};

const { read } = getStoreAccessors<MainState, State>('');

export const readDashboardMiniDrawer = read(getters.dashboardMiniDrawer);
export const readDashboardShowDrawer = read(getters.dashboardShowDrawer);
export const readHasAdminAccess = read(getters.hasAdminAccess);
export const readIsLoggedIn = read(getters.isLoggedIn);
export const readLoginError = read(getters.loginError);
export const readToken = read(getters.token);
export const readCompany = read(getters.company);
export const readPaymentMethods = read(getters.paymentMethods);
export const readUserProfile = read(getters.userProfile);
export const readFirstNotification = read(getters.firstNotification);
export const readIsAdmin = read(getters.isAdmin);
export const readIsManagerAndMore = read(getters.isManagerAndMore);
export const readIsSupervisorAndMore = read(getters.isSupervisorAndMore);
export const readIsAssistantAndMore = read(getters.isAssistantAndMore);
