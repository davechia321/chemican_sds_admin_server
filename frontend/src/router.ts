import Vue from 'vue';
import Router from 'vue-router';

Vue.use(Router);

export default new Router({
  mode: 'hash',
  base: process.env.BASE_URL,
  routes: [
    {
      path: '/demo',
      component: () =>
        import(/* webpackChunkName: "login" */ './views/Demo.vue'),
    },
    {
      path: '/',
      component: () => import('./views/components/common/LP.vue'),
      children: [
        {
          path: '',
          name: 'top',
          component: () =>
            import(/* webpackChunkName: "user" */ './views/Top.vue'),
        },
        {
          path: 'privacypolicy',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/client/PrivacyPolicy.vue'
            ),
        },
        {
          path: 'terms',
          component: () =>
            import(
              /* webpackChunkName: "user" */ './views/client/TermsOfUse.vue'
            ),
        },
        {
          path: 'login',
          name: 'login',
          // route level code-splitting
          // this generates a separate chunk (about.[hash].js) for this route
          // which is lazy-loaded when the route is visited.
          component: () =>
            import(/* webpackChunkName: "login" */ './views/Login.vue'),
        },
        {
          path: 'signup',
          component: () =>
            import(/* webpackChunkName: "login" */ './views/SignUp.vue'),
        },
        {
          path: 'inquiry',
          component: () =>
            import(/* webpackChunkName: "login" */ './views/Inquiry.vue'),
        },
        {
          path: 'quotation',
          name: 'quotation',
          component: () =>
            import(/* webpackChunkName: "login" */ './views/Quotation.vue'),
        },
        {
          path: 'reset-password',
          name: 'resetPassword',
          component: () =>
            import(/* webpackChunkName: "login" */ './views/ResetPassword.vue'),
        },
        {
          path: 'password-recovery',
          name: 'passwordRecovery',
          component: () =>
            import(
              /* webpackChunkName: "login" */ './views/PasswordRecovery.vue'
            ),
        },
      ],
    },
    // Temporarily created `Router` for visual design
    {
      path: '/test/dashboard',
      name: 'testDashboard',
      component: () => import('./views/client/Dashboard.vue'),
      children: [
        {
          path: 'sds-list',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/client/SdsList.vue'
            ),
        },
        {
          path: 'processing-sds',
          component: () =>
            import(
              /* webpackChunkName: "processing-sds" */ './views/client/SdsList.vue'
            ),
          props: { selectable: true }
        },
        {
          path: 'sds-download',
          component: () =>
            import(
              /* webpackChunkName: "sds-download" */ './views/client/SdsList.vue'
            ),
          props: { selectable: true, csvDownload: true }
        },
        {
          path: 'company/subscription/confirm',
          name: 'testcompanySubscriptionConfirm',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/client/CompanySubscriptionConfirm.vue'
            ),
        },
        {
          path: 'company/subscription',
          name: 'testcompanySubscription',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/client/CompanySubscription.vue'
            ),
        },
        {
          path: 'company/plan',
          name: 'testcompany',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/client/CompanyPlan.vue'
            ),
        },
        {
          path: 'company/users',
          name: 'testcompanyUsers',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/client/CompanyUsers.vue'
            ),
        },
        {
          path: 'company',
          name: 'testcompany',
          component: () =>
            import(
              /* webpackChunkName: "sds-list" */ './views/client/Company.vue'
            ),
        },
        {
          path: 'user',
          component: () =>
            import(/* webpackChunkName: "user" */ './views/client/User.vue'),
        },
      ],
    },
    {
      path: '/',
      component: () =>
        import(/* webpackChunkName: "start" */ './views/main/Start.vue'),
      children: [
        {
          path: '/dashboard',
          name: 'dashboard',
          component: () => import('./views/client/Dashboard.vue'),
          children: [
            {
              path: 'sds-list',
              component: () =>
                import(
                  /* webpackChunkName: "sds-list" */ './views/client/SdsList.vue'
                ),
            },
            {
              path: 'company/users',
              name: 'companyUsers',
              component: () =>
                import(
                  /* webpackChunkName: "sds-list" */ './views/client/CompanyUsers.vue'
                ),
            },
            {
              path: 'company/subscription/confirm',
              name: 'companySubscriptionConfirm',
              component: () =>
                import(
                  /* webpackChunkName: "sds-list" */ './views/client/CompanySubscriptionConfirm.vue'
                ),
            },
            {
              path: 'company/subscription',
              name: 'companySubscription',
              component: () =>
                import(
                  /* webpackChunkName: "sds-list" */ './views/client/CompanySubscription.vue'
                ),
            },
            {
              path: 'company/plan',
              name: 'companyPlan',
              component: () =>
                import(
                  /* webpackChunkName: "sds-list" */ './views/client/CompanyPlan.vue'
                ),
            },
            {
              path: 'company',
              name: 'company',
              component: () =>
                import(
                  /* webpackChunkName: "sds-list" */ './views/client/Company.vue'
                ),
            },
            {
              path: 'user',
              component: () =>
                import(
                  /* webpackChunkName: "user" */ './views/client/User.vue'
                ),
            },
          ],
        },
      ],
    },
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
