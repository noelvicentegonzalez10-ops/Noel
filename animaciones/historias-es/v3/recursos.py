"""Descarga en ./a los modelos, texturas y cielos CC0 (polyhaven.com) y las texturas de la Tierra (three.js).
Render: PH=<ruta>/a node render.js <three.module.js> <pirata|luna|guardia> <carpeta> full 24 4"""
import json,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor as T
UA='Mozilla/5.0 render-client'
def cu(u,o=None):
    if o and os.path.exists(o) and os.path.getsize(o): return
    if o: os.makedirs(os.path.dirname(o),exist_ok=True)
    r=subprocess.run(['curl','-sf','-m','100','--retry','3','-A',UA,u]+(['-o',o] if o else []),capture_output=True); 
    if r.returncode: print('FALLO',u,r.returncode)
    return r.stdout
def mod(a):
    a,res=(a.split(':')+['1k'])[:2]; f=json.loads(cu('https://api.polyhaven.com/files/'+a)); g=f['gltf'].get(res) or f['gltf']['1k']; g=g['gltf']; cu(g['url'],f'a/{a}/{a}.gltf'); [cu(v['url'],f'a/{a}/{k}') for k,v in g['include'].items()]; print(a,round((g['size']+sum(v['size'] for v in g['include'].values()))/1e6,1),'MB')
def tex(a):
    a,res=(a.split(':')+['1k'])[:2]; f=json.loads(cu('https://api.polyhaven.com/files/'+a)); 
    for k,n in (('Diffuse','d'),('nor_gl','n'),('Rough','r'),('Displacement','h')):
        if k in f and (n!='h' or a.startswith('moon')): cu(f[k][res]['jpg']['url'],f'a/t/{a}_{n}.jpg')
def hdr(a):
    a,res=(a.split(':')+['2k'])[:2]; f=json.loads(cu('https://api.polyhaven.com/files/'+a)); cu(f['hdri'][res]['hdr']['url'],f'a/h/{a}.hdr')
M='large_castle_door kite_shield GothicBed_01 wooden_lantern_01 CashRegister_01 boulder_01 brass_pan_01 brass_pot_01 dining_table dutch_ship_large_01 hanging_industrial_lamp lambis_shell lifebuoy namaqualand_boulder_02 russian_food_cans_01 rusted_spade_01 treasure_chest wooden_barrels_01 wooden_crate_01 wooden_cutting_board wooden_display_shelves_01 yellow_onion moon_rock_01 moon_rock_02 moon_rock_03 moon_rock_05'.split()
X='castle_wall_slates cobblestone_floor_08 aerial_grass_rock brick_wall_006 brown_leather checkered_pavement_tiles clay_roof_tiles coast_sand_01:2k dark_wood medieval_red_brick metal_plate moon_01 palm_tree_bark rusty_metal_02 weathered_brown_planks white_plaster_02 wood_table_worn'.split()
Hs='kloofendal_48d_partly_cloudy_puresky:4k qwantani_sunrise_puresky:4k qwantani_night_puresky warm_restaurant'.split()
B='https://raw.githubusercontent.com/'; E3=B+'mrdoob/three.js/r160/examples/textures/'
for u,o in ((E3+'planets/earth_atmos_2048.jpg','tierra.jpg'),(E3+'planets/earth_clouds_1024.png','nubes.png'),(E3+'waternormals.jpg','agua.jpg'),(B+'alecjacobson/common-3d-test-models/master/data/cow.obj','cow.obj')): cu(u,'a/x/'+o)
with T(12) as e: 
    for f,L in ((mod,M),(tex,X),(hdr,Hs)):
        for a in L: e.submit(lambda f=f,a=a:(f(a)) if 1 else 0).add_done_callback(lambda r,a=a: r.exception() and print('ERR',a,repr(r.exception())[:120]))
