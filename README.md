# БУЛЧИН — GYM LIFE · v1.0

Монгол хэлтэй, mobile-first, статик веб тоглоом. Гадаад package, API key, DB эсвэл build шаардлагагүй. WebGL ашигласан процедурын 3D дүрслэл: 17 булчингийн үзүүлэлт, тусдаа гар/хөл, 360° камер, хөдөлгөөнт дасгалын төхөөрөмж. Энэ нь бэлэн Blender/GLB skinning бүхий өндөр нарийвчлалтай модел биш; дараагийн хувилбарт custom rig/morph mesh-ээр солих боломжтой.

## GitHub → Vercel
1. ZIP задлаад шинэ GitHub repository-ийн root-д `public`, `vercel.json`, `package.json`, `README.md`, `tests`, `usion-service.example.json`, `.gitignore` файлуудыг upload хийнэ.
2. Vercel → Add New → Project → GitHub repository Import → Deploy. `vercel.json` нь static `public` output-ийг заасан. Environment variables, database, нэмэлт build шаардлагагүй. Framework preset Other, root `./`.
3. Vercel HTTPS URL-ийг нээгээд тоглоно. Usions Service Creator-д Game link хэлбэрээр HTTPS URL-ээ нэмнэ. `usion-service.example.json` бол бүртгэлийн leaderboard тохиргооны жишээ; Vercel автоматаар Usions-д бүртгэхгүй. Leaderboard enabled, order desc, mode rating (одоогийн score), metric score, max_score 10000. Хэрэв creator rating тохиргоо үзүүлэхгүй бол үйлчилгээний эзэмшигч платформоор тохируулна.

## Usions SDK
Хавсаргасан skill-ийн `SKILL.md` болон `references/sdk-reference.md`-ийн lifecycle, storage, leaderboard хэсгийг ашигласан. External URL учраас SDK-г HTML-д `https://usions.com/usion-sdk.js`-аас ачаална. `Usion.init(callback)`, `Usion.storage.get/set`, `Usion.leaderboard.submit/top/friends`, `Usion.user.openProfile` ашиглана. Guest/standalone localStorage, late INIT үед тусдаа хэрэглэгчийн хадгалалт руу шилжинэ. Cloud уншилт, бичилт алдаатай бол локал хадгалалт. Бодит дансны хэтэвч биш: бүх 100–500₮ үнэ нь тоглоомын виртуал мөнгө. Wallet payment, settlement, credentials ашиглаагүй. Skill ZIP, token, credentials файлыг төсөлд оруулаагүй.

## Тоглолт
20 дасгал, 8 механик (timing, rhythm, swipe, dual, alternating, hold, balance, rapid). Дасгал бүр 10 давталт, 40 секундийн дээд хугацаа, жингийн 3 сонголт, XP, шагнал, stamina. Зүүн/баруун тусдаа удирдлагатай дасгал нь тусдаа булчин хөгжүүлнэ. 100 түвшин. Өдөр солигдоход 500 виртуал ₮, 3 дасгалд 300₮, идэвхгүй үед дүрийн үзүүлэлт аажмаар өөрчлөгдөнө. SHOP бол шууд худалдан авалт. Arena нь асинхрон Fitness Score leaderboard, live multiplayer биш. Funny Arena байхгүй. Тоглоомын үзүүлэлт нь бодит фитнесийн зөвлөгөө биш.

## Шалгалт ба хязгаарлалт
`npm test` (Node syntax), `node tests/logic.cjs` (mock DOM/hostгүй логик) ажиллуулна. Browser navigation нь энэ хөгжүүлэлтийн орчинд ERR_BLOCKED_BY_ADMINISTRATOR тул бодит браузерийн дүрслэл, бүх input, iPhone/Android, Vercel deploy болон Usions real-host API-г баталгаажуулаагүй. Client-side score учраас anti-cheat сервер байхгүй. Үйлчилгээний тохиргоо хийгдэж, Usions host-д орсон үед л online rank ажиллана. Тоглоомын 3D хөдөлгөөн, графикийн чанарыг бодит төхөөрөмж дээр QA хийх шаардлагатай.
