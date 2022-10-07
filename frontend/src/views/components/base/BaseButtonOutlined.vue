<template>
  <v-btn
    @click="$emit('click')"
    color="primary"
    outlined
    :loading="isLoading"
    width="100%"
    :disabled="disabled"
  >
    {{ text }}
  </v-btn>
</template>

<script lang="ts">
import { Component, Vue, Prop } from 'vue-property-decorator';

@Component
export default class User extends Vue {
  @Prop({ type: String, default: '' })
  public text!: string;
  @Prop({ type: Boolean, default: false })
  public isLoading!: boolean;
  @Prop({ type: Boolean, default: false })
  public disabled!: boolean;
}
</script>
