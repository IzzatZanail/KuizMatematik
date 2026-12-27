/* Bank variasi dibina daripada susunan topik, format, dan gaya latihan dalam DOCX rujukan. */
(() => {
 const topicSets={
  1:['Nombor dan Operasi','Pecahan dan Perpuluhan','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Pengurusan Data dan Kebarangkalian'],
  2:['Nombor dan Operasi','Pecahan dan Perpuluhan','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Pengurusan Data dan Kebarangkalian'],
  3:['Nombor dan Operasi','Pecahan dan Perpuluhan','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Koordinat, Nisbah dan Kadaran','Pengurusan Data dan Kebarangkalian'],
  4:['Nombor dan Operasi','Pecahan, Perpuluhan dan Peratus','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Koordinat, Nisbah dan Kadaran','Pengurusan Data dan Kebarangkalian'],
  5:['Nombor dan Operasi','Pecahan, Perpuluhan dan Peratus','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Koordinat, Nisbah dan Kadaran','Algebra','Pengurusan Data dan Kebarangkalian'],
  6:['Nombor dan Operasi','Pecahan, Perpuluhan dan Peratus','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Koordinat, Nisbah dan Kadaran','Algebra','Pengurusan Data dan Kebarangkalian']
 };
 const questions={};
 const mc=(answer,wrong)=>[String(answer),...wrong.map(String)];
 function make(year,i){
  const topics=topicSets[year],topic=topics[i%topics.length],k=Math.floor(i/topics.length),q={id:`T${year}-${String(i+1).padStart(2,'0')}`,topic,type:'numeric'};
  if(topic==='Nombor dan Operasi'){
   const a=year===1?14+k*5:year===2?39+k*17:year===3?128+k*113:year===4?1024+k*905:year===5?12040+k*5371:125600+k*37921,b=year===1?2+k%7:year===2?8+k%9:year===3?10+k*5:year===4?125+k*17:year===5?240+k*33:1250+k*275;
   const op=k%4;
   if(op===0){q.prompt=`${a} + ${b} = ?`;q.answer=a+b;q.explanation=`Susun nombor mengikut nilai tempat, kemudian tambah: ${a} + ${b} = ${q.answer}.`;}
   if(op===1){q.prompt=`${a+b} − ${b} = ?`;q.answer=a;q.explanation=`Tolak ${b} daripada ${a+b}: jawapannya ${a}.`;}
   if(op===2){const x=year<3?6+k:12+k*3,y=3+k%5;q.prompt=`${x} × ${y} = ?`;q.answer=x*y;q.explanation=`${x} kumpulan sebanyak ${y}: ${x} × ${y} = ${q.answer}.`;}
   if(op===3){const y=2+k%8,x=y*(4+k*2);q.prompt=`${x} ÷ ${y} = ?`;q.answer=x/y;q.explanation=`Bahagikan ${x} kepada ${y} kumpulan sama banyak: ${x} ÷ ${y} = ${q.answer}.`;}
  } else if(topic.startsWith('Pecahan')){
   if(year<4&&k===5){q.prompt='Pecahan manakah lebih besar, 1/2 atau 1/4?';q.answer='1/2';q.type='choice';q.options=mc(q.answer,['1/4','Kedua-duanya sama']);q.explanation='Apabila satu benda dibahagi kepada 2 bahagian sama besar, setiap bahagian lebih besar daripada satu daripada 4 bahagian sama besar.';}
   else if(year<4){const den=[2,3,4,5,10][k%5],num=1+k%(den-1);q.prompt=`Tulis pecahan bagi ${num} bahagian daripada ${den} bahagian sama besar.`;q.answer=`${num}/${den}`;q.type='choice';q.options=mc(q.answer,[`${den}/${num}`,`${num}/${den+1}`,`${num+1}/${den}`]);q.explanation=`Pengangka ialah bahagian yang dipilih (${num}); penyebut ialah jumlah bahagian sama besar (${den}).`;}
   else {const pct=[20,25,40,50,60,75][k%6],whole=100+k*20;q.prompt=`Berapakah ${pct}% daripada ${whole}?`;q.answer=pct*whole/100;q.explanation=`${pct}% = ${pct}/100. Maka ${pct}/100 × ${whole} = ${q.answer}.`;}
  } else if(topic==='Wang'){
   const sen=year<3?130+k*35:435+k*47, tambah=year<3?30+k*10:100+k*25;q.prompt=`Harga barang RM${(sen/100).toFixed(2)}. Berapakah jumlah harga jika ditambah RM${(tambah/100).toFixed(2)}? (Jawab dalam RM)`;q.answer=Number(((sen+tambah)/100).toFixed(2));q.explanation=`Tambah nilai wang: RM${(sen/100).toFixed(2)} + RM${(tambah/100).toFixed(2)} = RM${q.answer.toFixed(2)}.`;
  } else if(topic==='Masa dan Waktu'){
   const h=2+k*2,m=[0,15,30,45][k%4];q.prompt=`Tukarkan ${h} jam ${m} minit kepada minit.`;q.answer=h*60+m;q.explanation=`${h} jam = ${h} × 60 = ${h*60} minit. Tambah ${m} minit: ${q.answer} minit.`;
  } else if(topic==='Ukuran dan Sukatan'){
   const n=3+k*2,unit=k%3;if(unit===0){q.prompt=`Tukarkan ${n} m kepada sentimeter.`;q.answer=n*100;q.explanation=`1 m = 100 cm, jadi ${n} × 100 = ${q.answer} cm.`;}if(unit===1){q.prompt=`Tukarkan ${n} kg kepada gram.`;q.answer=n*1000;q.explanation=`1 kg = 1 000 g, jadi ${n} × 1 000 = ${q.answer} g.`;}if(unit===2){q.prompt=`Tukarkan ${n} L kepada mililiter.`;q.answer=n*1000;q.explanation=`1 L = 1 000 ml, jadi ${n} × 1 000 = ${q.answer} ml.`;}
  } else if(topic==='Ruang dan Geometri'){
   if(k%2===0){const side=3+k;q.prompt=`Berapakah perimeter segi empat sama yang panjang sisinya ${side} cm?`;q.answer=side*4;q.explanation=`Perimeter = 4 × panjang sisi = 4 × ${side} = ${q.answer} cm.`;}else if(k===1){q.prompt='Berapakah bilangan bucu pada sebuah kubus?';q.answer=8;q.type='choice';q.options=mc(8,[6,12,4]);q.explanation='Sebuah kubus mempunyai 8 bucu.';}else if(k===3){q.prompt='Berapakah bilangan sisi pada semua permukaan sebuah kubus?';q.answer=12;q.type='choice';q.options=mc(12,[6,8,4]);q.explanation='Sebuah kubus mempunyai 12 sisi lurus.';}else{q.prompt='Berapakah bilangan permukaan rata pada sebuah kubus?';q.answer=6;q.type='choice';q.options=mc(6,[4,8,12]);q.explanation='Sebuah kubus mempunyai 6 permukaan rata yang sama bentuk.';}
  } else if(topic.startsWith('Koordinat')){
   if(k%2===0){const a=4+2*k,b=2+k%3,g=gcd(a,b);q.prompt=`Permudahkan nisbah ${a}:${b}.`;q.answer=`${a/g}:${b/g}`;q.type='choice';q.options=mc(q.answer,[`${a}:${b}`,`${b/g}:${a/g}`,`${a/g+1}:${b/g}`]);q.explanation=`Bahagikan kedua-dua nombor dengan faktor sepunya terbesar ${g}: ${q.answer}.`;}else{const price=3+k;q.prompt=`Jika sebatang pensel berharga RM${price}, berapakah harga ${2+k%5} batang pensel? (Jawab dalam RM)`;q.answer=price*(2+k%5);q.explanation=`Darab harga sebatang dengan bilangan pensel: RM${price} × ${2+k%5} = RM${q.answer}.`;}
  } else if(topic==='Algebra'){
   const n=3+k*2,c=2+k%7;q.prompt=`Cari nilai n jika n + ${c} = ${n+c}.`;q.answer=n;q.explanation=`Tolak ${c} pada kedua-dua belah: n = ${n+c} − ${c} = ${n}.`;
  } else {
   if(k%2===0){const a=2+k%5,b=1+k%4,c=3+k%3;q.prompt=`Data: ${a}, ${b}, ${c}. Cari min.`;q.answer=Number(((a+b+c)/3).toFixed(2));q.explanation=`Min = jumlah data ÷ bilangan data = (${a} + ${b} + ${c}) ÷ 3 = ${q.answer}.`;}else{const r=3+k%5,b=2+(k+1)%5;q.prompt=`Dalam beg ada ${r} guli merah dan ${b} guli biru. Warna manakah lebih berkemungkinan dipilih?`;q.answer=r===b?'Sama berkemungkinan':r>b?'Merah':'Biru';q.type='choice';q.options=mc(q.answer,['Merah','Biru','Sama berkemungkinan'].filter(x=>x!==q.answer));q.explanation=`Warna dengan bilangan guli lebih banyak lebih berkemungkinan dipilih. Bilangan merah ${r}, biru ${b}.`;}
  }
  if(q.type==='numeric' && i%4===3){q.type='choice';const correct=String(q.answer), n=Number(q.answer);q.options=mc(correct,[String(n+1),String(n-1),String(n+10)]);}
  q.options=q.options?Array.from(new Set(q.options)):undefined;
  q.rationale=`Dibangunkan dengan merujuk susunan topik dan gaya latihan dalam bank soalan DOCX yang dibekalkan. Item ini ialah variasi baharu dan perlu dipadankan dengan DSKP terkini oleh guru.`;
  return q;
 }
 function gcd(a,b){return b?gcd(b,a%b):a;}
 for(let year=1;year<=6;year++)questions[year]=Array.from({length:36},(_,i)=>make(year,i));
 window.QUESTION_BANK={version:'1.0-dokumen-rujukan',source:'Bank_Soalan_Matematik_Tahun_1-6_Lengkap.docx',verified:false,topicSets,questions};
})();
