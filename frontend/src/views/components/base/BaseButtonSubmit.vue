<template>
  <v-btn depressed @click="$emit('click')" color="primary">
    {{ text }}
  </v-btn>
</template>

<script lang="ts">
import { Component, Vue, Prop } from 'vue-property-decorator';

@Component
export default class User extends Vue {
  @Prop({ type: String, default: '' })
  public text!: string;
}
</script>
