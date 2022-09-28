<template>
  <v-card outlined>
    <slot name="header">
      <v-card-title class="justify-center" style="background-color: #eeeeee">
        {{ header }}
      </v-card-title>
    </slot>
    <v-divider />
    <slot name="content"></slot>
    <slot name="action"></slot>
  </v-card>
</template>

<script lang="ts">
import { Component, Vue, Prop } from 'vue-property-decorator';

@Component
export default class User extends Vue {
  @Prop({ type: String, default: '' })
  public header!: string;
}
</script>
