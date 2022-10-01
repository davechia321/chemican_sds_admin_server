<template>
  <v-btn
    text
    @click="$emit('click')"
    :color="color"
    :loading="isLoading"
    width="100%"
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
  @Prop({ type: String, default: 'primary' })
  public color!: string;
  @Prop({ type: Boolean, default: false })
  public isLoading!: boolean;
}
</script>
