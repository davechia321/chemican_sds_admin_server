import Vue from 'vue';
import Router from 'vue-router';

import RouterComponent from './components/RouterComponent.vue';

Vue.use(Router);

export default new Router({
  mode: 'hash',
  base: process.env.BASE_URL,
  routes: [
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
      ],
    },
    // Temporarily created `Router` for visual design
    {
      path: '/dashboard',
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
          path: 'company',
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
          path: 'recover-password',
          component: () =>
            import(
              /* webpackChunkName: "recover-password" */ './views/PasswordRecovery.vue'
            ),
        },
        {
          path: 'reset-password',
          component: () =>
            import(
              /* webpackChunkName: "reset-password" */ './views/ResetPassword.vue'
            ),
        },
        {
          path: 'main',
          component: () =>
            import(/* webpackChunkName: "main" */ './views/main/Main.vue'),
          children: [
            {
              path: 'dashboard',
              component: () =>
                import(
                  /* webpackChunkName: "main-dashboard" */ './views/main/Dashboard.vue'
                ),
            },
            {
              path: 'profile',
              component: RouterComponent,
              redirect: 'profile/view',
              children: [
                {
                  path: 'view',
                  component: () =>
                    import(
                      /* webpackChunkName: "main-profile" */ './views/main/profile/UserProfile.vue'
                    ),
                },
                {
                  path: 'edit',
                  component: () =>
                    import(
                      /* webpackChunkName: "main-profile-edit" */ './views/main/profile/UserProfileEdit.vue'
                    ),
                },
                {
                  path: 'password',
                  component: () =>
                    import(
                      /* webpackChunkName: "main-profile-password" */ './views/main/profile/UserProfileEditPassword.vue'
                    ),
                },
              ],
            },
            {
              path: 'admin',
              component: () =>
                import(
                  /* webpackChunkName: "main-admin" */ './views/main/admin/Admin.vue'
                ),
              redirect: 'admin/users/all',
              children: [
                {
                  path: 'users',
                  redirect: 'users/all',
                },
                {
                  path: 'users/all',
                  component: () =>
                    import(
                      /* webpackChunkName: "main-admin-users" */ './views/main/admin/AdminUsers.vue'
                    ),
                },
                {
                  path: 'users/edit/:id',
                  name: 'main-admin-users-edit',
                  component: () =>
                    import(
                      /* webpackChunkName: "main-admin-users-edit" */ './views/main/admin/EditUser.vue'
                    ),
                },
                {
                  path: 'users/create',
                  name: 'main-admin-users-create',
                  component: () =>
                    import(
                      /* webpackChunkName: "main-admin-users-create" */ './views/main/admin/CreateUser.vue'
                    ),
                },
              ],
            },
            {
              path: 'prices',
              component: () =>
                import(
                  /* webpackChunkName: "main-prices" */ './views/main/Price.vue'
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
});
