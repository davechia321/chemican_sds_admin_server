<template>
    <v-main>
        <AppBar></AppBar>
        <div class="main-container">
            <StatusBar></StatusBar>
            <div class="wrap-container">
                <router-view></router-view>
            </div>
        </div>
    </v-main>
</template>
  
<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';
import AppBar from '@/views/components/views/dashboard/AppBar.vue';
import StatusBar from '@/views/components/views/dashboard/StatusBar.vue';

@Component({
    components: {
        AppBar, StatusBar
    }
})
export default class Dashboard extends Vue {

}
</script>
  
  
<style lang="scss" scoped>

</style>
  