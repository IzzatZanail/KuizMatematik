from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

OUT = Path('Bank_Soalan_Matematik_Tahun_1-6_Lengkap.docx')

def make_topic(year, topic):
    qs=[]
    def add(q,a): qs.append((q,str(a)))
    if topic=='Nombor dan Operasi':
        base=[100,1000,10000,100000,1000000,10000000][year-1]
        for i in range(20):
            x=(i+2)*(year*3+7); y=(i%7+1)*(year+2)
            typ=i%5
            if year==1:
                x=(i*3+12); y=(i%5+1)*2
                if i%2: add(f'{x} + {y} = ____', x+y)
                else: add(f'{x+y} − {y} = ____', x)
                continue
            if typ==0:
                n=x*10 if year>=4 else x
                add(f'Bundarkan {n:,} kepada nilai tempat yang sesuai: '+('ribu terdekat.' if year>=4 else 'puluh terdekat.'), f'{round(n/(1000 if year>=4 else 10))*(1000 if year>=4 else 10):,}')
            elif typ==1: add(f'{x:,} + {y:,} = ____', f'{x+y:,}')
            elif typ==2:
                a=x+y+10; add(f'{a:,} − {y:,} = ____', f'{x+10:,}')
            elif typ==3: add(f'{x} × {year+i%4+2} = ____', f'{x*(year+i%4+2):,}')
            else:
                d=year+i%5+2; v=d*(i+3); add(f'{v} ÷ {d} = ____', v//d)
    elif topic in ('Pecahan dan Perpuluhan','Pecahan, Perpuluhan dan Peratus'):
        for i in range(20):
            a=2+(i%5); n=1+(i% (a-1));
            if year==1:
                den=[2,4,4,4][i%4]; num=[1,1,2,3][i%4]
                add(f'Tulis pecahan bagi {num} bahagian daripada {den} bahagian sama besar.', f'{num}/{den}')
            elif year==2:
                den=[2,3,4,5,10][i%5]; num=1+(i%(den-1))
                add(f'Tulis pecahan bagi {num} bahagian daripada {den} bahagian sama besar.', f'{num}/{den}')
            elif year<=4:
                x=(i%8+1)/10; y=(i%5+1)/100
                if i%2: add(f'{x:.1f} + {y:.2f} = ____', f'{x+y:.2f}')
                else: add(f'Tukarkan {n}/{a} kepada pecahan setara dengan penyebut {a*2}.', f'{n*2}/{a*2}')
            else:
                vals=[(25,100),(40,100),(75,100),(20,100),(60,100)]
                p=vals[i%5][0]
                if i%2: add(f'{p}% daripada {100+25*i} = ____', f'{p*(100+25*i)//100}')
                else: add(f'Tukarkan {p}/100 kepada peratus.', f'{p}%')
    elif topic=='Wang':
        for i in range(20):
            a=1.25+year*.4+i*.35; b=.5+(i%6)*.25
            if year==1:
                a=.5+(i%10)*.5; b=.2+(i%4)*.1
            elif year==2:
                a=1+(i%15)*.4; b=.2+(i%6)*.2
            if i%3==0: add(f'Harga sebuah buku RM{a:.2f}. Berapakah harga 2 buah buku?', f'RM{a*2:.2f}')
            elif i%3==1: add(f'Jumlah wang RM{a+b:.2f}. Baki selepas membayar RM{b:.2f} ialah?', f'RM{a:.2f}')
            else: add(f'RM{a:.2f} + RM{b:.2f} = ____', f'RM{a+b:.2f}')
    elif topic=='Masa dan Waktu':
        for i in range(20):
            h=year+i%5+1; m=(i%4)*15
            if year==1:
                hour=1+i%12
                if i%2==0: add(f'Jarum minit pada angka 12 dan jarum jam pada angka {hour}. Apakah waktu yang ditunjukkan?', f'{hour:02d}:00')
                else: add(f'Jarum minit bergerak dari angka 12 ke angka 6. Berapa minit telah berlalu?', 30)
                continue
            if i%2==0: add(f'Tukarkan {h} jam {m} minit kepada minit.', h*60+m)
            else:
                start=8*60+(i*17)%180; dur=35+15*(i%5); end=start+dur
                add(f'Aktiviti bermula pada {start//60:02d}:{start%60:02d} dan berlangsung {dur} minit. Pukul berapakah aktiviti tamat?', f'{end//60:02d}:{end%60:02d}')
    elif topic=='Ukuran dan Sukatan':
        for i in range(20):
            if year==1:
                a=i%5+2; b=i%3+1
                if i%3==0: add(f'Pita A sepanjang {a} klip kertas. Pita B sepanjang {b} klip kertas. Pita manakah lebih panjang?', 'Pita A' if a>b else ('Pita B' if b>a else 'Sama panjang'))
                elif i%3==1: add(f'Beg A berjisim {a} blok. Beg B berjisim {b} blok. Beg manakah lebih berat?', 'Beg A' if a>b else ('Beg B' if b>a else 'Sama berat'))
                else: add(f'Bekas A mengandungi {a} cawan air. Bekas B mengandungi {b} cawan air. Bekas manakah mengandungi lebih banyak air?', 'Bekas A' if a>b else ('Bekas B' if b>a else 'Sama banyak'))
            elif i%3==0:
                m=i+year+1; add(f'Tukarkan {m} m kepada sentimeter.', m*100)
            elif i%3==1:
                kg=i+2; add(f'Tukarkan {kg} kg kepada gram.', kg*1000)
            else:
                l=i+1; add(f'{l} L bersamaan berapa mililiter?', l*1000)
    elif topic=='Ruang dan Geometri':
        for i in range(20):
            s=i%5+2
            if year<=2:
                if i%2==0:
                    shape_data=[('segi tiga',3),('segi empat sama',4),('segi empat tepat',4),('bulatan',0)][i%4]
                    add(f'Namakan bentuk 2D yang mempunyai {shape_data[1]} sisi lurus'+(' dan tiada bucu.' if shape_data[1]==0 else '.'), shape_data[0])
                else:
                    faces=[6,8,1,2][i%4]; add(f'Berapakah bilangan permukaan rata pada sebuah kubus?', 6)
            elif i%4==0: add(f'Berapakah perimeter segi empat sama yang sisinya {s+year} cm?', 4*(s+year))
            elif i%4==1: add(f'Sebuah segi empat tepat berukuran {s+year} cm × {s+2} cm. Berapakah luasnya?', (s+year)*(s+2))
            elif i%4==2: add(f'Berapakah bilangan sisi pada bentuk 2D yang mempunyai {s+1} bucu?', s+1)
            else: add(f'Berapakah bilangan permukaan rata pada kubus?', 6)
    elif topic=='Pengurusan Data dan Kebarangkalian':
        for i in range(20):
            a=i%6+2; b=i%4+1; c=i%5+3
            if year<=3:
                if i%2==0: add(f'Carta menunjukkan {a} murid memilih bola sepak dan {b} memilih badminton. Berapa jumlah murid?', a+b)
                else: add(f'Carta menunjukkan {a} murid memilih bola sepak dan {b} memilih badminton. Aktiviti manakah paling ramai dipilih?', 'Bola sepak' if a>b else ('Badminton' if b>a else 'Sama banyak'))
            elif i%4==0: add(f'Data: {a}, {b}, {c}. Cari min.', f'{(a+b+c)/3:g}')
            elif i%4==1: add(f'Data: {a}, {b}, {a}, {c}, {a}. Apakah mod?', a)
            elif i%4==2: add(f'Data: {a}, {b}, {c}. Cari jumlah data.', a+b+c)
            else: add(f'Dalam beg ada {a} guli merah dan {b} guli biru. Warna manakah lebih berkemungkinan dipilih?', 'Merah' if a>b else ('Biru' if b>a else 'Sama kemungkinan'))
    elif topic=='Koordinat, Nisbah dan Kadaran':
        for i in range(20):
            a=i%6+2; b=i%4+1
            if i%2==0: add(f'Permudahkan nisbah {a*2}:{b*2}.', f'{a}:{b}')
            else: add(f'Jika 1 buku berharga RM{a}, berapakah harga {b+2} buku?', f'RM{a*(b+2):.2f}')
    elif topic=='Algebra':
        for i in range(20):
            x=i+year+2; c=i%7+1
            if i%2==0: add(f'Cari nilai n jika n + {c} = {x+c}.', x)
            else: add(f'Cari nilai n jika {c} × n = {c*x}.', x)
    return qs

# Year-specific broad topic map, aligned to progression of KSSR primary mathematics.
topics={
1:['Nombor dan Operasi','Pecahan dan Perpuluhan','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Pengurusan Data dan Kebarangkalian'],
2:['Nombor dan Operasi','Pecahan dan Perpuluhan','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Pengurusan Data dan Kebarangkalian'],
3:['Nombor dan Operasi','Pecahan dan Perpuluhan','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Koordinat, Nisbah dan Kadaran','Pengurusan Data dan Kebarangkalian'],
4:['Nombor dan Operasi','Pecahan, Perpuluhan dan Peratus','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Koordinat, Nisbah dan Kadaran','Pengurusan Data dan Kebarangkalian'],
5:['Nombor dan Operasi','Pecahan, Perpuluhan dan Peratus','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Koordinat, Nisbah dan Kadaran','Algebra','Pengurusan Data dan Kebarangkalian'],
6:['Nombor dan Operasi','Pecahan, Perpuluhan dan Peratus','Wang','Masa dan Waktu','Ukuran dan Sukatan','Ruang dan Geometri','Koordinat, Nisbah dan Kadaran','Algebra','Pengurusan Data dan Kebarangkalian']}

def set_cell_shading(cell, fill):
    tcPr=cell._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),fill); tcPr.append(shd)

doc=Document(); sec=doc.sections[0]
sec.top_margin=Inches(.65); sec.bottom_margin=Inches(.65); sec.left_margin=Inches(.8); sec.right_margin=Inches(.8)
styles=doc.styles
styles['Normal'].font.name='Arial'; styles['Normal'].font.size=Pt(10)
styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'),'Arial')
for name,size,color in [('Title',26,'17365D'),('Heading 1',19,'17365D'),('Heading 2',13,'2878A0'),('Heading 3',11,'333333')]:
    st=styles[name]; st.font.name='Arial'; st.font.size=Pt(size); st.font.bold=True; st.font.color.rgb=RGBColor.from_string(color); st._element.rPr.rFonts.set(qn('w:eastAsia'),'Arial')

p=doc.add_paragraph(style='Title'); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run('Bank Soalan Matematik Tahun 1 hingga 6')
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run('Latihan mengikut topik dengan skema jawapan'); r.bold=True; r.font.size=Pt(14); r.font.color.rgb=RGBColor(40,120,160)
doc.add_paragraph('Koleksi ini mengandungi latihan Matematik sekolah rendah yang disusun mengikut tahun dan topik. Setiap topik menyediakan 20 soalan. Skema jawapan bagi semua tahun disediakan selepas bahagian latihan. Bahan ini disusun berasaskan skop umum KSSR Semakan 2017; susunan dan penekanan topik boleh berbeza mengikut rancangan pengajaran sekolah.')
doc.add_paragraph('Nama murid: ____________________________________     Kelas: ______________     Tarikh: ______________')
doc.add_heading('Cara menjawab',level=1)
doc.add_paragraph('Jawab semua soalan pada ruang yang disediakan atau dalam buku latihan. Tunjukkan jalan kerja bagi soalan pengiraan. Untuk soalan yang meminta unit, tulis unit yang betul bersama jawapan.')

bank={}
for y, tps in topics.items():
    doc.add_page_break(); doc.add_heading(f'Tahun {y}',level=1)
    doc.add_paragraph(f'Jumlah topik: {len(tps)}    |    20 soalan bagi setiap topik')
    bank[y]={}
    for idx,t in enumerate(tps,1):
        doc.add_heading(f'{idx}. {t}',level=2)
        pairs=make_topic(y,t); bank[y][t]=pairs
        for i,(q,a) in enumerate(pairs,1):
            p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(4); p.paragraph_format.keep_together=True
            p.add_run(f'{i}. {q} ')
            p.add_run('Jawapan: ______________________________')

doc.add_page_break(); doc.add_heading('Skema Jawapan',level=1)
doc.add_paragraph('Jawapan disenaraikan mengikut tahun, topik dan nombor soalan. Untuk soalan berbentuk penerangan, jawapan setara yang tepat boleh diterima.')
for y,tps in topics.items():
    doc.add_heading(f'Tahun {y}',level=1)
    for idx,t in enumerate(tps,1):
        doc.add_heading(f'{idx}. {t}',level=2)
        pairs=bank[y][t]
        # Compact 2-column numbered key table; maintains question alignment.
        table=doc.add_table(rows=0, cols=4); table.style='Table Grid'; table.autofit=True
        for j in range(10):
            cells=table.add_row().cells
            for off in (0,2):
                k=j+(0 if off==0 else 10)
                cells[off].text=str(k+1)
                cells[off+1].text=pairs[k][1]
            for row in table.rows[-1:]:
                for c in row.cells:
                    for p in c.paragraphs:
                        p.paragraph_format.space_after=Pt(1)
                        for run in p.runs: run.font.size=Pt(9)
        doc.add_paragraph().paragraph_format.space_after=Pt(1)

# Footer with page number field
for section in doc.sections:
    f=section.footer.paragraphs[0]; f.alignment=WD_ALIGN_PARAGRAPH.CENTER
    f.add_run('Bank Soalan Matematik Tahun 1 hingga 6  |  Halaman ')
    fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); f._p.append(fld)

doc.core_properties.title='Bank Soalan Matematik Tahun 1 hingga 6'
doc.core_properties.subject='Latihan Matematik sekolah rendah mengikut topik berserta skema jawapan'
doc.core_properties.author=''
doc.save(OUT)
print(f'{OUT.resolve()} | {sum(len(v) for v in topics.values())} topik | {sum(len(v)*20 for v in topics.values())} soalan')
