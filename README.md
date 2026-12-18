# Ukrainian License Plate Font

Незалежне цифрове відтворення літер і цифр українських номерних знаків. Шрифт підходить для друку декалей і 3D-моделювання штампованих табличок. Розміри для масштабних моделей авто розраховано за висотою символів на оригінальному знаку — 70 мм.

*An independent digital reconstruction of Ukrainian vehicle registration lettering. The font can be used to print decals or model embossed license plates in 3D. The dimensions for scale model cars are based on a full-size character height of 70 mm.*

![Український номерний знак / Ukrainian license plate — AA 1234 AA](docs/sample.svg)

**[TTF](https://raw.githubusercontent.com/klevytskyi/ukrainian-license-plate-font/main/fonts/UkrainianLicensePlateFont-Regular.ttf)** · **[OTF](https://raw.githubusercontent.com/klevytskyi/ukrainian-license-plate-font/main/fonts/UkrainianLicensePlateFont-Regular.otf)** · [Шрифти й офлайн-демо / Fonts and offline demo (ZIP)](https://github.com/klevytskyi/ukrainian-license-plate-font/releases/download/v1.101/UkrainianLicensePlateFont-1.101.zip) · [Контури / Outlines](sources/glyphs.json)

## Розміри для моделей / Scale model dimensions

| Масштаб<br>Scale | Висота символів, мм<br>Character height, mm | Кегль, мм<br>Font size, mm | Кегль, пт<br>Font size, pt |
| :--- | ---: | ---: | ---: |
| 1:1 | 70 | 100 | 283,46 |
| 1:18 | 3,89 | 5,56 | 15,75 |
| 1:43 | 1,63 | 2,33 | 6,59 |
| 1:64 | 1,09 | 1,56 | 4,43 |

## Набір символів / Character set

![Латиниця, українські літери й цифри / Latin letters, Ukrainian letters and digits](docs/glyphs.svg)

25 латинських літер (без `W`), 12 українських літер і 10 цифр. Малі літери відображаються як великі.

*25 Latin letters (excluding `W`), 12 Ukrainian letters and 10 digits. Lowercase letters map to uppercase glyphs.*

## Джерела / Sources

[Наказ МВС України від 2 березня 2021 року № 166](https://zakon.rada.gov.ua/laws/show/z0353-21#Text)<br>
*Order No. 166 of the Ministry of Internal Affairs of Ukraine, 2 March 2021*

| Креслення та зразки / Drawings and samples | Файл / File |
| --- | --- |
| [Додаток 7 / Annex 7](https://zakon.rada.gov.ua/laws/show/z0353-21#n197) | [Літери / Letters (DOCX)](https://zakon.rada.gov.ua/laws/file/text/133/f504462n474.docx) |
| [Додаток 8 / Annex 8](https://zakon.rada.gov.ua/laws/show/z0353-21#n199) | [Цифри / Digits (DOCX)](https://zakon.rada.gov.ua/laws/file/text/133/f504462n469.docx) |
| [Єдині зразки / Standard designs](https://zakon.rada.gov.ua/laws/show/z0353-21#n217) | [Номерні знаки / License plates (DOCX)](https://zakon.rada.gov.ua/laws/file/text/133/f504462n471.docx) |

| ДСТУ для звірки / Standards for comparison | Параметр / Reference |
| --- | --- |
| [ДСТУ 4278:2019, п. 3.8 / DSTU 4278:2019, § 3.8 (PDF)](https://taxoport.com/wp-content/uploads/2020/05/dstu_42782019_dorozhniy_transport_znaki_nomerni_transportnik.pdf#page=10) | Набір літер / Letter set |
| [Проєкт зміни № 1 до ДСТУ 4278:2012 / Draft amendment 1 to DSTU 4278:2012 (PDF)](https://patrul.in.ua/pdf/dstu-4278.pdf#page=4) | Розташування символів / Character layout |

<details>
<summary>Збірка / Build · Python 3.10+</summary>

```sh
python3 -m pip install -r requirements.txt
python3 tools/build.py
python3 tools/specimen.py
python3 tools/check.py
```

</details>

## Ліцензії / Licenses

- Шрифт і вихідні контури / Font and source outlines — [SIL OFL 1.1](OFL.txt)
- Код і демо / Code and demo — [MIT](tools/LICENSE)

Автор проєкту не заявляє прав на офіційні документи, стандарти чи визначені ними форми символів.

*The project author claims no rights to official documents, standards or the letter and digit shapes they specify.*

[Закон України «Про авторське право і суміжні права», ст. 8 / Law of Ukraine on Copyright and Related Rights, Article 8](https://zakon.rada.gov.ua/laws/show/2811-20#Text)
