<template>
  <div>
    <v-snackbar :color="currentNotificationColor" v-model="show">
      <v-progress-circular
        class="ma-2"
        indeterminate
        v-show="showProgress"
      ></v-progress-circular
      >{{ currentNotificationContent }}
      <v-btn text @click.native="close">閉じる</v-btn>
    </v-snackbar>
  </div>
</template>
<script setup lang="ts">
import { ref, computed, watch } from 'vue';

import { store } from '@/store/index';
import { dispatchRemoveNotification } from '@/store/main/actionsMain';
import { readFirstNotification } from '@/store/main/getters';
import { commitRemoveNotification } from '@/store/main/mutations';
import { AppNotification } from '@/store/main/state';

const show = ref<boolean>(false);
const showProgress = ref<boolean>(false);
const currentNotification = ref<AppNotification | boolean>(false);

const hide = async (): Promise<void> => {
  show.value = false;
  // @ts-ignore
  await new Promise((resolve, reject) => setTimeout(() => resolve(), 500));
};

const close = async (): Promise<void> => {
  await hide();
  await removeCurrentNotification();
};

const removeCurrentNotification = async (): Promise<void> => {
  if (
    currentNotification.value &&
    typeof currentNotification.value !== 'boolean'
  ) {
    commitRemoveNotification(store, currentNotification.value);
  }
};

const firstNotification = ref<AppNotification | false>(
  readFirstNotification(store)
);

const currentNotificationContent = computed((): string => {
  // @ts-ignore
  return (currentNotification.value && currentNotification.value.content) || '';
});

const currentNotificationColor = computed((): string => {
  return (
    // @ts-ignore
    (currentNotification.value && currentNotification.value.color) || 'info'
  );
});

const setNotification = async (
  notification: AppNotification | false
): Promise<void> => {
  if (show.value) {
    await hide();
  }
  if (notification) {
    currentNotification.value = notification;
    showProgress.value = notification.showProgress || false;
    show.value = true;
  } else {
    currentNotification.value = false;
  }
};

watch(
  () => store.state.main.notifications[0],
  async (newNotification: any, oldNotification: any) => {
    if (newNotification !== currentNotification.value) {
      await setNotification(newNotification);
      if (newNotification) {
        dispatchRemoveNotification(store, {
          notification: newNotification,
          timeout: 6500,
        });
      }
    }
  },
  { deep: true }
);
</script>
