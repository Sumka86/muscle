# БУЛЧИН — GYM LIFE · v1.3

Монгол хэлтэй, mobile-first, статик веб тоглоом. Гадаад package, API key, DB эсвэл build шаардлагагүй. WebGL ашигласан процедурын 3D дүрслэл: 17 булчингийн үзүүлэлт, тусдаа гар/хөл, 360° камер, хөдөлгөөнт дасгалын төхөөрөмж. v1.2: зөөлөн торон их бие, булчингийн хэмжээний илүү тод өөрчлөлт, нүүр/үс/хувцас, тусдаа дүрслэлийн камер. WebGL байхгүй бол ижил 3D координат, дүр ба хөдөлгөөнийг Canvas 2D дээр гүнээр эрэмбэлэн дүрслэх LITE 3D горим ажиллана. Энэ нь Blender/GLB skinning бүхий өндөр нарийвчлалтай модел биш.

## v1.3 шинэчлэлт
- Цайвар крем, кобальт цэнхэр, коралл улбар шар, лаванда өнгөний шинэ визуал систем; хуучин ногоон интерфейсийг бүхэлд нь сольсон.
- Шинэ SVG навигац, брэндийн тэмдэг, өдрийн ахицын карт, SHOP/Arena/Rank-ийн тусдаа hero хэсэг. GYM сонголтын дэлгэцээс 3D тайзыг нуун дасгалын картуудыг илүү томоор харуулна.
- Дасгалын live удирдлага, progress, цэнхэр timing zone, улбар шар action товч. 20 SVG дасгалын дүрслэл болон 3D/WebGL, Canvas fallback орчны өнгө шинэчлэгдсэн.
- Бүх 20 дасгал, 17 булчингийн өөрчлөлт, 100 түвшин, виртуал хэтэвч, Usions storage/leaderboard API ба хадгалалтын түлхүүрүүд хэвээр. Моделийн үндсэн геометрийг энэ хувилбарт солиогүй.
- v1.3 шалгалт: npm test, Chromium inline DOM/Canvas горимд бодит товшилт, бүх 20 дасгалын эхлүүлэлт болон синтетик үр дүн бүртгэх, SHOP, Arena/Rank, 320/375/390/430/1024px өргөнүүд. GPU/WebGL болон бодит Usions/Vercel орчны шалгалт хийгдээгүй.

## v1.2 шинэчлэлт (өмнөх хувилбар)
- Спортын ногоон өнгө, шинэ нүүр дэлгэц, өдөр тутмын ахицын карт, дэлгүүр/эрэмбэд хэрэггүй 3D тайз нуугдана.
- 20 дасгал тус бүрийн өөрийн SVG дүрслэл, булчингийн шүүлтүүр, дасгалын удирдлагын тайлбар, давталтын progress.
- Дасгал эхлэхэд навигац нуугдах, жижиг дэлгэцэд удирдлага ил харагдах, PC хоёр багана.
- Хагас дасгалын бодит ахицыг хадгална, бүтэн дасгал л өдрийн бонусын тоонд орно.
- v1.0-ийн `bulchin-v1:<owner>` localStorage болон `bulchin_v1` Usions storage түлхүүр хэвээр.

## GitHub → Vercel
1. ZIP задлаад шинэ GitHub repository-ийн root-д `public`, `vercel.json`, `package.json`, `README.md`, `tests`, `usion-service.example.json`, `.gitignore` файлуудыг upload хийнэ.
2. Vercel → Add New → Project → GitHub repository Import → Deploy. `vercel.json` нь static `public` output-ийг заасан. Environment variables, database, нэмэлт build шаардлагагүй. Framework preset Other, root `./`.
3. Vercel HTTPS URL-ийг нээгээд тоглоно. Usions Service Creator-д Game link хэлбэрээр HTTPS URL-ээ нэмнэ. `usion-service.example.json` бол бүртгэлийн leaderboard тохиргооны жишээ; Vercel автоматаар Usions-д бүртгэхгүй. Leaderboard enabled, order desc, mode rating (одоогийн score), metric score, max_score 10000. Хэрэв creator rating тохиргоо үзүүлэхгүй бол үйлчилгээний эзэмшигч платформоор тохируулна.

## Usions SDK
Хавсаргасан skill-ийн `SKILL.md` болон `references/sdk-reference.md`-ийн lifecycle, storage, leaderboard хэсгийг ашигласан. External URL учраас SDK-г HTML-д `https://usions.com/usion-sdk.js`-аас ачаална. `Usion.init(callback)`, `Usion.storage.get/set`, `Usion.leaderboard.submit/top/friends`, `Usion.user.openProfile` ашиглана. Guest/standalone localStorage, late INIT үед тусдаа хэрэглэгчийн хадгалалт руу шилжинэ. Cloud уншилт, бичилт алдаатай бол локал хадгалалт. Бодит дансны хэтэвч биш: бүх 100–500₮ үнэ нь тоглоомын виртуал мөнгө. Wallet payment, settlement, credentials ашиглаагүй. Skill ZIP, token, credentials файлыг төсөлд оруулаагүй.

## Тоглолт
20 дасгал, 8 механик (timing, rhythm, swipe, dual, alternating, hold, balance, rapid). Дасгал бүр 10 давталт, 40 секундийн дээд хугацаа, жингийн 3 сонголт, XP, шагнал, stamina. Зүүн/баруун тусдаа удирдлагатай дасгал нь тусдаа булчин хөгжүүлнэ. 100 түвшин. Өдөр солигдоход 500 виртуал ₮, 3 дасгалд 300₮, идэвхгүй үед дүрийн үзүүлэлт аажмаар өөрчлөгдөнө. SHOP бол шууд худалдан авалт. Arena нь асинхрон Fitness Score leaderboard, live multiplayer биш. Funny Arena байхгүй. Тоглоомын үзүүлэлт нь бодит фитнесийн зөвлөгөө биш.

## Шалгалт ба хязгаарлалт
`npm test` нь Node syntax болон логик тестийг ажиллуулна. Chromium дээр HTML/CSS/JS-ийг inline болгож, WebGL боломжгүй үед Canvas fallback дүрс гарч байгааг, цэсийн бодит товшилт, булчингийн шүүлтүүр, Biceps Curl-ийн давталт, зүүн/баруун ялгаатай өсөлт, 20 дасгал эхлүүлэх ба загварчилсан үр дүн бүртгэх, SHOP мөнгө хасалт, Arena, rank локал горим, 320/375/390/430/1024px өргөнүүдийг шалгасан. Бүх мини тоглоомын бүтэн гүйцэтгэлийг бодит хэрэглэгчийн хөдөлгөөнөөр тоглоогүй. Браузерийн navigation болон WebGL тус орчинд хязгаарлагдсан тул Vercel URL, GPU дүрслэл, бодит iPhone/Android төхөөрөмж болон Usions host API-г шалгаагүй. Client-side score учраас anti-cheat сервер байхгүй. Leaderboard нь платформын тохиргооноос хамаарна. SHOP нь виртуал тоглоомын мөнгө бөгөөд Usions-ийн бодит төлбөр хийгдэхгүй.
