import { User } from '@/interfaces/vuex/user';
import { Company } from '@/interfaces/vuex/company';
import { PaymentMethod } from '@/interfaces/vuex/paymentMethod';

export interface AppNotification {
    content: string;
    color?: string;
    showProgress?: boolean;
}

export interface MainState {
    token: string;
    isLoggedIn: boolean | null;
    logInError: boolean;
    userProfile: User | null;
    company: Company | null;
    paymentMethods: Array<PaymentMethod>;
    dashboardMiniDrawer: boolean;
    dashboardShowDrawer: boolean;
    notifications: AppNotification[];
}
