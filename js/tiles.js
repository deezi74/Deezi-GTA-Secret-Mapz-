// GTADB map tiles (CC BY 4.0, gtadb.org and contributors), packed into atlas images by tools/tiles_build.py.
// Game coordinates: x east, y north (metres). Pixel at zoom z = ((x+16384), (16384-y)) * 2^z / 32.
(function(){
  const CRS = L.extend({}, L.CRS.Simple, {transformation: new L.Transformation(1/32, 512, -1/32, 512)});
  const ll = (x, y) => L.latLng(y, x);
  const small = Math.min(screen.width, screen.height) < 700;
  class Atlas {
    constructor(man, base){this.man=man;this.base=base;this.cache=new Map();this.limit=small?8:20;
      this.have={};for(const z in man.zooms)this.have[z]=new Set(man.zooms[z].files)}
    get(z, ax, ay){const key=z+'/'+ax+'_'+ay;if(!this.have[z]||!this.have[z].has(ax+'_'+ay))return null;
      let e=this.cache.get(key);if(e){this.cache.delete(key);this.cache.set(key,e);return e}
      e=new Promise((res,rej)=>{const im=new Image();im.decoding='async';im.onload=()=>res(im);im.onerror=rej;im.src=this.base+'tiles/'+key+'.jpg'});
      this.cache.set(key,e);
      while(this.cache.size>this.limit){const k=this.cache.keys().next().value;const old=this.cache.get(k);this.cache.delete(k);old.then(im=>{im.src=''}).catch(()=>{})}
      return e}
    // draws native tile (z, tx, ty) into ctx at (dx, dy, size)
    async draw(ctx, z, tx, ty, dx, dy, size){
      const zi=this.man.zooms[z];if(!zi)return false;const at=zi.atlas;
      const p=this.get(z,Math.floor(tx/at),Math.floor(ty/at));
      if(!p){ctx.fillStyle=this.man.ocean||'#2f90b0';ctx.fillRect(dx,dy,size,size);return true}
      try{const im=await p;ctx.drawImage(im,(tx%at)*256,(ty%at)*256,256,256,dx,dy,size,size);return true}catch(e){return false}}
  }
  const Layer = L.GridLayer.extend({
    initialize(atlas, opts){this.atlas=atlas;L.GridLayer.prototype.initialize.call(this,opts)},
    createTile(c, done){const t=document.createElement('canvas');t.width=t.height=256;const ctx=t.getContext('2d');
      this.atlas.draw(ctx,c.z,c.x,c.y,0,0,256).then(()=>done(null,t),e=>done(e,t));return t}
  });
  window.LeonidaTiles = {CRS, ll, Atlas, layer:(atlas)=>new Layer(atlas,{tileSize:256,minNativeZoom:0,maxNativeZoom:6,minZoom:-2,maxZoom:9,noWrap:true,updateWhenIdle:small,keepBuffer:small?1:2,className:'basemap'})};
})();
