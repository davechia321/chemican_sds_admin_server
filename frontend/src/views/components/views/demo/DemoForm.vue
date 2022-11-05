<template>
  <v-form :value="isValidForm" @input="$emit('update:isValidForm', $event)">
    <v-file-input
      @change="$emit('update:file', $event)"
      :value="file"
      :rules="[rules.required, rules.fileSize]"
      :show-size="1024"
      counter
      accept=".pdf"
      label="Please put your sds file here to try."
      name="file"
      hint="Only accept .pdf file extension"
      dense
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop } from 'vue-property-decorator';
import { fileSize, required } from '@/lib/rule';

export interface DemoFormData {
  file: File | null;
}

@Component
export default class DemoForm extends Vue {
  @Prop({ type: File, required: false, default: null })
  public file!: File | null;
  @Prop({ type: Boolean, required: true })
  public isValidForm!: boolean;

  public rules = {
    required: required,
    fileSize: fileSize,
  };
}
</script>

<style></style>
