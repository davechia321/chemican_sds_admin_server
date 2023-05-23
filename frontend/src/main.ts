import '@babel/polyfill';
// Import Component hooks before component definitions
import vuetify from '@/plugins/vuetify';
import store from '@/store';
import Vue from 'vue';
import App from './App.vue';
import './component-hooks';
import './plugins/vee-validate';
import './plugins/vuetify';
//import './registerServiceWorker';
import router from './router';

require('./styles/styles.scss');
require('./styles/layout.css');

Vue.config.productionTip = false;

new Vue({
  router,
  store,
  render: (h) => h(App),
  vuetify,
}).$mount('#app');
