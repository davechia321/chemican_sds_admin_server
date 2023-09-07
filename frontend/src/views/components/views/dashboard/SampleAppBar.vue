<template>
  <v-app-bar app class="top-bar wrap-container">
    <div class="d-flex justify-start align-center">
      <div class="pr-md-9">
        <router-link
          v-if="$vuetify.breakpoint.mdAndUp"
          :to="{ name: 'sdsList' }"
        >
          <img
            src="/img/top/logo.min.svg"
            alt="ケミカン - SDSを正確にデータ化"
            width="150"
            height="44"
          />
        </router-link>
        <router-link v-else :to="{ name: 'sdsList' }">
          <img
            src="/img/top/logo.min.svg"
            alt="ケミカン - SDSを正確にデータ化"
            width="150"
            height="44"
          />
        </router-link>
      </div>
      <v-tabs class="top-menu-tabs" color="#057857">
        <v-tab :to="{ name: 'sample' }">リスト</v-tab>
      </v-tabs>
    </div>

    <v-spacer></v-spacer>
  </v-app-bar>
</template>

<script setup lang="ts">
import { checkRevision } from '@/revision_check';
import router from '@/router';
import DashboardMenu from '@/views/components/common/DashboardMenu.vue';
import { onMounted } from 'vue';

defineProps({
  isExporting: {
    type: Boolean,
    default: false,
  },
  exportDialog: {
    type: Boolean,
    default: false,
  },
});
const serviceHelpUrl = process.env.VUE_APP_SERVICE_HELP_DOCUMENT;
const contactPageUrl = process.env.VUE_APP_CONTACT_PAGE;
const openDialog = (): void => {
  emits('update:exportDialog', true);
};

const closeDialog = (): void => {
  emits('update:exportDialog', false);
};

const emits = defineEmits<{
  (e: 'exportToExcel'): void;
  (e: 'update:exportDialog', exportDialog: boolean): void;
}>();

const exportToExcel = (): void => {
  emits('exportToExcel');

  return;
};

onMounted(async () => {
  const env = process.env.VUE_APP_ENV;
  if (env === 'production' || env === 'staging') {
    try {
      await checkRevision();
    } catch (error) {
      console.error('Error checking revision:', error);
      router.push({ name: 'login' });
    }
  }
});
</script>
