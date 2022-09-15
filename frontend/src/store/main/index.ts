import { mutations } from './mutations';
import { getters } from './getters';
import { actions } from './actions';
import { MainState } from './state';
import { NewUser } from '@/lib/constructor/vuex/user';
import { NewCompany } from '@/lib/constructor/vuex/company';
import { NewPaymentMethod } from '@/lib/constructor/vuex/paymentMethod';

const defaultState: MainState = {
  isLoggedIn: null,
  token: '',
  logInError: false,
  company: { ...NewCompany },
  paymentMethods: [...NewPaymentMethod],
  userProfile: { ...NewUser },
  dashboardMiniDrawer: false,
  dashboardShowDrawer: true,
  notifications: [],
};

export const mainModule = {
  state: defaultState,
  mutations,
  actions,
  getters,
};
