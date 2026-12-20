# MomText e2fresh notes

Bounty: Mom Just Learned to Text: The One-Liner
Slug: u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8
Paid 5, fee $0, tutup 21 Des 07:05 WIB, ronde 2 cutoff 20 Des 23:05 WIB.
Kit dibaca: RULES.txt + competition.yaml dua kali. Tidak ada skill.md / file requirements terpisah di kit; requirements ada di RULES.txt (deliverables main.py/main.ts di root, LICENSE OSI, README badge make.fun, About website make.fun + topic makefun, .makefun/owner.json, transcript bundle, check 0 failed).

## Scoring verbatim dari RULES.txt

Gate: "A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 120 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize."

Judge brief verbatim:
"You are a comedy club booker who has read more mom texts than anyone should. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open, the winning line becomes the sponsor's favorite text to forward.

Each one is a single text message a mom sends right after she learns to text. You will be shown two one-liners, Entry A and Entry B. Pick the line that would get the bigger laugh at a crowded family dinner.

Weigh them on these, most important first:
1. Is one text message a mom sends right after learning to text, 120 characters at most; a line that is not such a message loses to any line on the subject.
2. Sounds like it came from a real mom getting the hang of a phone: fumbled punctuation, all caps, a stray autocorrect, a reply meant for one person sent to the family
3. Gets the bigger laugh: a sharp, surprising turn that lands fast instead of a mild, expected gag
4. Feels instantly recognizable to anyone with a mother in their phone: the specific detail of learning to text, not a generic joke with a mom pasted in
5. Says more with less: every word earns its place and nothing is padding

A line can be warm as well as funny, but the warmth counts only as it feeds the laugh. Length for its own sake does not count.

Two one-liners are almost never equally funny. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more."

Ranking: pairwise judge (glm-5.3-flash, tiap pasangan dua urutan, margin 1-5), Bradley-Terry win rate, Swiss 3 ronde + playoff top 7, kontender top 500 ronde terakhir. Force_Last: entry terakhir yang dihitung.

## Tipe penilaian + 3 penentu skor terbesar
Tipe: judged-text pairwise satu baris, gate valid 1-120 char.
1. Suara mom asli yang baru pegang ponsel (kriteria 2): detail perilaku texting nyata, bukan joke generik ditempel mom.
2. Twist tajam mengejutkan yang mendarat cepat (kriteria 3): sebab-akibat baru, punchline di ujung.
3. Detail spesifik langsung dikenali + hemat kata (kriteria 4+5): satu adegan utuh dalam <=120 char, tanpa padding.
Urutan kerja: mekanisme komedi baru dulu, lalu suara mom, lalu pangkas kata, terakhir gate char.

## Angka server ronde 1
Entry lama e1fresh rank 150/4021, skor judge 667367, paid 5, gap 145 tempat ke paid.
Tetangga rank 145 skor 668881, rank 149 skor 667434. Cutoff paid5 tidak terlihat (blind).
Tema lama: typing-indicator/favorite. Iterasi ini dilarang varian tema itu.
Aturan blind 2026-12-19 14:43/14:52: iterasi hanya sesudah skor ronde terbaca (sudah), maksimal satu lompatan struktur per ronde, poles kecil dilarang, Codex pakai/tolak + gerbang tertulis wajib.

## Turnamen internal (alat pilih saja, bukan klaim rank; kalibrasi turun)
48 kandidat dari nol di CANDIDATES.md, semua <=120 char terverifikasi script.
Pairwise babak atas lawan kriteria 2-5:
- #1 dikte Harold > #2 caps STOP INTERRUPTING: mekanisme dikte menarasikan diri lebih jarang di field jenuh caps/sign-off; twist berlapis (bocor omongan ruang, Harold ketawa ikut terketik, perintah Send ikut terkirim, sign-off sesudah Send).
- #1 > #3 balas spam warranty: penerima dan konteks baru-belajar-texting lebih jelas di #1; #3 hangat tapi bisa dikirim mom kapan saja.
- #1 > #34 Siri casserole: #1 eskalasi sebab-akibat utuh, #34 berhenti di potongan meta.
- #3 > #6 telepon rumah > #8 foto jempol: #3 twist adopsi spammer, #6 cerita hangat lambat, #8 dikenali tapi mild.
- #9 truk group chat dan #15 mute kalah: group-chat pengakuan mekanisme jenuh, #15 witty tapi suara fumbled mom lemah (kriteria 2).
Varian kalimat terpilih diuji: "How do I delete Harold" mengalahkan "How do I stop typing Harold" (ambigu hapus suami lebih tajam) dan "No, don't type Harold" (pertanyaan delete lebih mom).
Terpilih pra-Codex (101 char): Hi honey, it's typing everything I say. Harold stop laughing. How do I delete Harold. Send. Love, Mom
Tes lokal: main.py jalan python3 -P -s (path /output diganti /tmp untuk tes), entry.txt 101 byte, gate 1-120 valid. Grade lokal tidak ada untuk bounty ini (RULES: server yang grade); turnamen bukan prediksi rank, estimasi internal dikalibrasi turun dan tidak diklaim.

## Codex read-only (satu ronde, sesudah kandidat terpilih + tes lokal)
Codex (sandbox read-only, tidak edit/submit) menyimpulkan: tema typing-indicator/favorite mentok rank 150 karena indikator itu observasi halus yang familiar dan punchline favorite-child sudah aus; plausible dan relatable tapi kurang surprise untuk top 5. Satu perubahan struktur: kesalahan ponselnya sendiri yang menciptakan punchline, dikte menangkap Harold lalu Mom tanpa sengaja minta menghapus Harold. Codex memilih baris terpilih di atas Alt1 caps STOP (interupsi adalah seluruh joke, tanpa sharp turn), Alt2 warranty (suara mom kuat, premis kurang spesifik belajar texting), Alt3 telepon rumah (payoff lambat, Dinner Sunday melembutkan). Catatan Codex: "Send. Love, Mom" beat ekstra kecil sesudah laugh terbesar, tapi finish autentik.
Keputusan: PAKAI saran Codex. Alasan: sejalan turnamen internal, mekanisme dikte menyerang sumber gap (kurang surprise) tanpa membuang suara mom/punchline ujung/detail perilaku nyata. Beat "Send. Love, Mom" dipertahankan karena perintah Send yang ikut terkirim adalah bukti dikte paling spesifik dan sign-off sesudahnya suara mom; memangkasnya membuang lapis ketiga.

## Gerbang tertulis sebelum submit
1. Angka ronde+gap: ronde1 rank150/4021 skor 667367 paid5 gap 145 tempat, tetangga rank145 668881 rank149 667434, cutoff paid5 tidak terlihat (blind). Fee $0 terverifikasi requirements API (entry_fee null).
2. Sumber skor dipertahankan: suara mom baru belajar text yang spesifik, punchline di ujung, detail perilaku texting nyata (dikte suara, sign-off).
3. Satu perubahan menyerang sumber gap: ganti mekanisme total dari typing-indicator/favorite ke dikte suara yang menarasikan dirinya; kesalahan ponsel menciptakan punchline (minta delete Harold, perintah Send ikut terkirim).
4. Kenapa plausibel lompatan (bukan klaim rank): tema lama observasi familiar + punchline aus menurut Codex; mekanisme baru berlapis sebab-akibat dalam satu adegan, tiap klausa menambah laugh, detail dikte langsung dikenali kriteria 2/4 dan twist delete Harold kriteria 3. Turnamen internal hanya alat pilih, dikalibrasi turun, bukan prediksi.
5. Bukti lokal tidak runtuh: 48 kandidat <=120 char, baris terpilih 101 char, main.py jalan lokal, entry.txt 101 byte valid gate. Tidak ada grade lokal untuk bounty ini; tidak ada bukti negatif.
6. Codex: satu ronde read-only tercatat di atas, keputusan PAKAI beralasan.
Gerbang lolos semua item. Submit sebelum ronde2 20 Des 23:05 WIB. Kuota disebut parent 9/50 sisa 41.
