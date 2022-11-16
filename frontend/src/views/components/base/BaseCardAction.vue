<template>
  <v-card-actions>
    <v-btn
      color="error"
      text
      :disabled="!valid"
      @click="postDelete"
      v-if="isDeletable"
    >
      実行する
    </v-btn>
    <v-spacer />
    <v-btn color="cancel" text @click="deactivate"> キャンセル </v-btn>
    <v-btn
      color="primary"
      text
      :disabled="!valid"
      @click="submit"
      v-if="isSubmittable"
    >
      実行する
    </v-btn>
  </v-card-actions>
</template>

<script setup lang="ts">
defineProps({
  isSubmittable: {
    type: Boolean,
    required: false,
    default: false,
  },
  isDeletable: {
    type: Boolean,
    required: false,
    default: false,
  },
  valid: {
    type: Boolean,
    required: false,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'deactivate'): void;
  (e: 'submit'): void;
  (e: 'delete'): void;
}>();

const deactivate = (): void => {
  emits('deactivate');
};

const submit = (): void => {
  emits('submit');
};

const postDelete = (): void => {
  emits('delete');
};
</script>
