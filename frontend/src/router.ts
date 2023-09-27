import Vue from 'vue';
import Router, { Route } from 'vue-router';

import { store } from '@/store/index';
import { dispatchCheckLoggedIn } from '@/store/main/actionsMain';
import {
  readIsAdmin,
  readIsAssistantAndMore,
  readIsLoggedIn,
  readIsManagerAndMore,
} from '@/store/main/getters';

Vue.use(Router);

const isLogin = async (): Promise<boolean> => {
  await dispatchCheckLoggedIn(store);

  return !!readIsLoggedIn(store);
};

export default new Router({
  mode: 'hash',
  base: process.env.BASE_URL,
  routes: [
    {
      path: '/demo',
      component: () =>
        import(/* webpackChunkName: "login" */ './views/main/general/Demo.vue'),
    },
    {
      path: '/sample',
      name: 'sample',
      component: () => import('./views/main/general/SampleDashboard.vue'),
    },
    {
      path: '/sample2',
      name: 'sample2',
      component: () => import('./views/main/general/SampleDashboard2.vue'),
    },
    {
      path: '/admin/sample',
      name: 'adminSample',
      component: () => import('./views/main/general/SampleAdminDashboard.vue'),
    },
    {
      path: '/',
      component: () => import('./views/components/common/LP.vue'),
      children: [
        {
          path: '',
          name: 'top',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/main/general/Top.vue'
            ),
        },
        {
          path: 'privacypolicy',
          name: 'privacypolicy',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/main/general/PrivacyPolicy.vue'
            ),
        },
        {
          path: 'terms',
          name: 'terms',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/main/general/TermsOfUse.vue'
            ),
        },
        {
          path: 'login',
          name: 'login',
          // route level code-splitting
          // this generates a separate chunk (about.[hash].js) for this route
          // which is lazy-loaded when the route is visited.
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/main/general/Login.vue'
            ),
        },
        {
          path: 'signup/activation',
          name: 'activation',
          component: () =>
            import(
              /* webpackChunkName: "userActivation" */ './views/main/general/UserActivation.vue'
            ),
        },
        {
          path: 'signup',
          name: 'signUp',
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/main/general/SignUp.vue'
            ),
        },
        {
          path: 'inquiry',
          name: 'inquiry',
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/main/general/Inquiry.vue'
            ),
        },
        // 料金体系は各社で異なるため、一旦コメントアウト
        // {
        //   path: 'quotation',
        //   name: 'quotation',
        //   component: () =>
        //     import(
        //       /* webpackChunkName: "login" */ './views/main/general/Quotation.vue'
        //     ),
        // },
        {
          path: 'reset-password',
          name: 'resetPassword',
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/main/general/ResetPassword.vue'
            ),
        },
        {
          path: 'password-recovery',
          name: 'passwordRecovery',
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/main/general/PasswordRecovery.vue'
            ),
        },
        {
          path: 'unregister',
          name: 'unregister',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/main/general/UnregisterServiceWorker.vue'
            ),
        },
      ],
    },
    {
      path: '/dashboard',
      name: 'dashboard',
      component: () => import('./views/main/general/Dashboard.vue'),
      beforeEnter: async (to: Route, from: Route, next) => {
        const isLoggedIn = await isLogin();
        if (isLoggedIn) {
          next();
        } else {
          next({ name: 'login', query: { redirect: to.fullPath } });
        }
      },
      children: [
        {
          path: 'sds/upload',
          name: 'sdsUpload',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/main/general/SdsUpload.vue'
            ),
        },
        {
          path: 'sds/index',
          name: 'sdsList',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/main/general/SdsList.vue'
            ),
        },
        {
          path: 'sds/index/processing',
          name: 'sdsProcessing',
          component: () =>
            import(
              /* webpackChunkName: "processing-sds" */ './views/main/general/SdsProcessing.vue'
            ),
        },
        {
          path: 'sds/index/processed',
          name: 'sdsSecondCheckDone',
          component: () =>
            import(
              /* webpackChunkName: "processing-sds" */ './views/main/general/SdsSecondCheckDoneList.vue'
            ),
        },
        {
          path: 'dynamic/list',
          name: 'sdsDynamicList',
          component: () =>
            import(
              /* webpackChunkName: "processing-sds" */ './views/main/general/SdsDynamicList.vue'
            ),
        },
        {
          path: 'dynamic/list/:id',
          name: 'sdsDynamicListResult',
          component: () =>
            import(
              /* webpackChunkName: "processing-sds" */ './views/main/general/SdsDynamicListResult.vue'
            ),
        },
        {
          path: 'sds/index/error',
          name: 'sdsError',
          component: () =>
            import(
              /* webpackChunkName: "error-sds" */ './views/main/general/SdsError.vue'
            ),
        },
        {
          path: 'company/users',
          name: 'companyUsers',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/main/general/CompanyUsers.vue'
            ),
        },
        {
          path: 'company/whitelist_ips',
          name: 'companyWhitelistIps',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/main/general/CompanyWhitelistIps.vue'
            ),
        },
        // {
        //   path: 'company/subscription/confirm',
        //   name: 'companySubscriptionConfirm',
        //   component: () =>
        //     import(
        //       /* webpackChunkName: "sds-list" */ './views/main/general/CompanySubscriptionConfirm.vue'
        //     ),
        // },
        // {
        //   path: 'company/subscription',
        //   name: 'companySubscription',
        //   component: () =>
        //     import(
        //       /* webpackChunkName: "sds-list" */ './views/main/general/CompanySubscription.vue'
        //     ),
        // },
        // {
        //   path: 'company/plan',
        //   name: 'companyPlan',
        //   component: () =>
        //     import(
        //       /* webpackChunkName: "sds-list" */ './views/main/general/CompanyPlan.vue'
        //     ),
        // },
        {
          path: 'company',
          name: 'company',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/main/general/Company.vue'
            ),
        },
        {
          path: 'user',
          name: 'user',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/main/general/User.vue'
            ),
        },
      ],
    },
    // {
    //   path: '/admin',
    //   component: () => import('./views/components/common/AdminLP.vue'),
    //   children: [
    //     {
    //       path: 'login',
    //       name: 'admin-login',
    //       // route level code-splitting
    //       // this generates a separate chunk (about.[hash].js) for this route
    //       // which is lazy-loaded when the route is visited.
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "login" */ './views/main/admin/Login.vue'
    //         ),
    //     },
    //   ],
    // },
    // {
    //   path: '/admin/dashboard',
    //   name: 'adminDashboard',
    //   component: () => import('./views/main/admin/Dashboard.vue'),
    //   beforeEnter: async (to: Route, from: Route, next) => {
    //     const isLoggedIn = await isLogin();
    //     const hasAdminOrAssistantRole = await readIsAssistantAndMore(store);

    //     if (isLoggedIn && hasAdminOrAssistantRole) {
    //       next();
    //     } else {
    //       next({ name: 'sdsList' });
    //     }
    //   },
    //   children: [
    //     {
    //       path: 'users',
    //       name: 'adminUsers',
    //       beforeEnter: async (to: Route, from: Route, next) => {
    //         const hasAdminRole = await readIsAdmin(store);

    //         if (hasAdminRole) {
    //           next();
    //         } else {
    //           next({ name: 'adminSdsBeforeStart' });
    //         }
    //       },
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/AdminUsers.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/index/assort',
    //       name: 'adminSdsAssort',
    //       beforeEnter: async (to: Route, from: Route, next) => {
    //         const hasRole = await readIsAssistantAndMore(store);

    //         if (hasRole) {
    //           next();
    //         } else {
    //           next({ name: 'adminSdsBeforeStart' });
    //         }
    //       },
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsListAssort.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/index/before-start',
    //       name: 'adminSdsBeforeStart',
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsListBeforeStart.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/index/processing',
    //       name: 'adminSdsProcessing',
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsListProcessing.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/index/completed',
    //       name: 'adminSdsCompleted',
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsListCompleted.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/upload/:fileUuid',
    //       name: 'adminSdsUpload',
    //       props: true,
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsUpload.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/completed/:fileUuid',
    //       name: 'adminSdsCompletedDetail',
    //       props: true,
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsCompleted.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/index/crosscheck',
    //       name: 'adminSdsCrossCheckBeforeStart',
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsListBeforeCrossCheck.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/index/crosscheck/processing',
    //       name: 'adminSdsCrossCheckProcessing',
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsListCrossCheckProcessing.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/index/crosscheck/completed',
    //       name: 'adminSdsCrossCheckCompleted',
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsListCrossCheckCompleted.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/index/crosscheck/processing/:sdsId',
    //       name: 'adminSdsCrossCheckDetail',
    //       props: true,
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsCrossCheckDetail.vue'
    //         ),
    //     },
    //     {
    //       path: 'dynamiclist',
    //       name: 'adminDynamicList',
    //       props: true,
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/AdminDynamicList.vue'
    //         ),
    //     },
    //     {
    //       path: 'sds/index/all',
    //       name: 'adminSdsList',
    //       props: true,
    //       component: () =>
    //         import(
    //           /* webpackChunkName: "sds-list" */ './views/main/admin/SdsListAdmin.vue'
    //         ),
    //       beforeEnter: async (to: Route, from: Route, next) => {
    //         const hasAdminRole = await readIsManagerAndMore(store);

    //         if (hasAdminRole) {
    //           next();
    //         } else {
    //           next({ name: 'adminSdsBeforeStart' });
    //         }
    //       },
    //     },
    //   ],
    // },
    {
      path: '/*',
      redirect: '/',
    },
  ],
  // @ts-ignore
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition;
    }
    if (to.hash) {
      return { selector: to.hash };
    }

    return { x: 0, y: 0 };
  },
});
