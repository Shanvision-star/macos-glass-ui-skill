<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue';
import { mountGlass } from 'macos-glass-ui-skill';
import 'macos-glass-ui-skill/glass.css';
const root = ref(null); let dispose;
onMounted(() => { dispose = mountGlass(root.value); });
onBeforeUnmount(() => dispose?.());
</script>
<template><section ref="root" data-mg-root><button data-mg-control="regular">Explore</button></section></template>
