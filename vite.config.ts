import { defineConfig } from 'vite';
export default defineConfig({base:'./', build:{rollupOptions:{input:{main:'index.html',assets:'ASSET_PREVIEW.html'}}}, server:{port:4177}});
