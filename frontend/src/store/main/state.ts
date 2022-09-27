import { Company } from '@/interfaces/vuex/company';
import { PaymentMethod } from '@/interfaces/vuex/paymentMethod';
import { User } from '@/interfaces/vuex/user';

export interface AppNotification {
  content: string;
  color?: string;
  showProgress?: boolean;
}

export interface MainState {
  token: string;
  isLoggedIn: boolean | null;
  logInError: boolean;
  userProfile: User;
  company: Company;
  paymentMethods: Array<PaymentMethod>;
  dashboardMiniDrawer: boolean;
  dashboardShowDrawer: boolean;
  notifications: AppNotification[];
}
