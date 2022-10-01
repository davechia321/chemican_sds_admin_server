import { NewCompany } from '@/lib/constructor/vuex/company';
import { NewPaymentMethod } from '@/lib/constructor/vuex/paymentMethod';
import { NewUser } from '@/lib/constructor/vuex/user';
import { actions } from './actions';
import { getters } from './getters';
import { mutations } from './mutations';
import { MainState } from './state';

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
