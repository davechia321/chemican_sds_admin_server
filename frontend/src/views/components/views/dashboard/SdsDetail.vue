<template>
    <v-card class="d-flex">
      <v-container class="fill-height">
        <v-row
          align="center"
          justify="center"
        >
          <v-btn
            color="pink"
            dark
            @click.stop="drawer = !drawer"
          >
            Toggle
          </v-btn>
        </v-row>
      </v-container>
  
      <v-navigation-drawer
        v-model="drawer"
        absolute
        temporary
        right
        
      >
        <v-list-item>
          <v-list-item-avatar>
            <v-img src="https://randomuser.me/api/portraits/men/78.jpg"></v-img>
          </v-list-item-avatar>
  
          <v-list-item-content>
            <v-list-item-title>John Leider</v-list-item-title>
          </v-list-item-content>
        </v-list-item>
  
        <v-divider></v-divider>
  
        <v-list dense>
          <v-list-item
            link
          >
            <v-list-item-icon>
              <v-icon>asdf</v-icon>
            </v-list-item-icon>
  
            <v-list-item-content>
              <v-list-item-title>hgg</v-list-item-title>
            </v-list-item-content>
          </v-list-item>
        </v-list>
      </v-navigation-drawer>
    </v-card>
</template>
  
<script setup lang="ts">
import { ref, reactive, watch } from "vue";

interface Props {
    drawer?: boolean
}
const {
    drawer = false
} = defineProps<Props>()

const notifications = false
const sound = true
const widgets = false

</script>
        
<style>
.v-dialog:not(.v-dialog--fullscreen) {
    bottom: 0 !important;
    right: 0 !important;
    position: absolute !important;
}

.sds-detail {
    margin: 0 !important;
}
</style>