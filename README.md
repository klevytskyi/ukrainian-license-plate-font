# Ukrainian License Plate Font

![Зразок шрифту на макеті українського номерного знака з написом AA 1234 AA](docs/sample.svg)

**[Завантажити шрифт і демо (ZIP)](https://github.com/klevytskyi/ukrainian-license-plate-font/releases/download/v1.101/UkrainianLicensePlateFont-1.101.zip)** · [TTF](https://raw.githubusercontent.com/klevytskyi/ukrainian-license-plate-font/main/fonts/UkrainianLicensePlateFont-Regular.ttf) · [OTF](https://raw.githubusercontent.com/klevytskyi/ukrainian-license-plate-font/main/fonts/UkrainianLicensePlateFont-Regular.otf) · [Джерела](#джерела)

Цифрове відтворення літер і цифр українських автомобільних номерів для векторної графіки, масштабних моделей і CAD. Контури побудовано за кресленнями на сітці для символів заввишки 70 мм. Це незалежний проєкт без офіційної сертифікації.

*An independent digital reconstruction of Ukrainian vehicle registration lettering. Download the ZIP, open `examples/index.html` to try the font offline, or install either the TTF or the OTF.*

## Як спробувати

1. Розпакуйте архів і відкрийте [`examples/index.html`](examples/index.html) у браузері. Змініть `AA 1234 AA` у полі під зразком. Сторінка завантажує шрифт із сусідньої теки `fonts` і працює локально.
2. Для роботи в редакторі встановіть **один** із двох файлів. У них однакові назва сімейства й ширини символів. TTF містить квадратичні криві, OTF — кубічні.
3. Виберіть **Ukrainian License Plate Font** у накресленні **Regular**. Введіть `AA 1234 AA` латиницею або `АА 1234 АА` кирилицею. Обидва варіанти виглядають однаково.

## Приклади використання

### Векторна графіка й CAD

Створіть текстовий об’єкт із написом `AA 1234 AA`, залиште стандартні інтервали та перетворіть текст на контури. Щоб зберегти пропорції, масштабуйте всю групу за висотою видимих літер.

| Висота літери | Кегль у мм, якщо редактор задає розмір em | Видима ширина напису |
| ---: | ---: | ---: |
| 70 мм | 100 мм | 463,1 мм |
| 7 мм | 10 мм | 46,31 мм |
| 3,89 мм у масштабі 1∶18 | 5,56 мм | 25,73 мм |

У шрифті 1000 одиниць на em, висота літер і цифр — 700. Тому для заданої висоти літери поділіть її на 0,7, щоб отримати кегль. Ширина в таблиці враховує два пробіли й виміряна між зовнішніми краями першої та останньої літери. Для масштабу 1∶18 значення округлено після обчислення.

Рамка, прапор і позначення країни на [ілюстрації](docs/sample.svg) намальовані окремо. Шрифт формує сам напис.

### HTML і CSS

Збережіть цей приклад поруч із текою `fonts`. Для сторінки в підтеці `examples` використайте шлях `../fonts/`, як у [демо](examples/index.html).

```html
<style>
  @font-face {
    font-family: "Ukrainian License Plate Font";
    src: url("./fonts/UkrainianLicensePlateFont-Regular.ttf") format("truetype");
    font-weight: 400;
    font-display: swap;
  }

  .plate {
    font: 400 clamp(2rem, 14vw, 8rem)/1 "Ukrainian License Plate Font", sans-serif;
    white-space: nowrap;
  }
</style>

<span class="plate">AA 1234 AA</span>
```

## Набір символів

![25 латинських літер, 12 українських літер і цифри від 0 до 9](docs/glyphs.svg)

| Група | Символи |
| --- | --- |
| Українські літери | `А В Е І К М Н О Р С Т Х` |
| Латинські літери | `A B C D E F G H I J K L M N O P Q R S T U V X Y Z` |
| Цифри | `0 1 2 3 4 5 6 7 8 9` |
| Пробіли | звичайний `U+0020` і нерозривний `U+00A0` |

Малі літери відображаються як великі. Літери спільної форми в обох абетках використовують ті самі контури. Загалом є **35 різних накреслень літер і цифр**. Літера `W` у цьому наборі відсутня.

## Джерела

**Креслення.** За основу взято [Вимоги до номерних знаків транспортних засобів, затверджені наказом МВС України від 2 березня 2021 року № 166](https://zakon.rada.gov.ua/laws/show/z0353-21#Text), розділ III, пункт 12. В обох додатках використано сітки для висоти 70 мм.

- [Додаток 7. Шрифти літер](https://zakon.rada.gov.ua/laws/show/z0353-21#n197) · [Креслення у DOCX](https://zakon.rada.gov.ua/laws/file/text/133/f504462n474.docx)
- [Додаток 8. Шрифти цифр](https://zakon.rada.gov.ua/laws/show/z0353-21#n199) · [Креслення у DOCX](https://zakon.rada.gov.ua/laws/file/text/133/f504462n469.docx)
- [Єдині зразки номерних знаків транспортних засобів](https://zakon.rada.gov.ua/laws/show/z0353-21#n217) · [Зразки у DOCX](https://zakon.rada.gov.ua/laws/file/text/133/f504462n471.docx)

**ДСТУ для порівняння.** Для звірки набору літер і вигляду знаків різних років використано такі матеріали. Посилання ведуть на сторонні копії документів.

- [ДСТУ 4278:2019, п. 3.8 (PDF)](https://taxoport.com/wp-content/uploads/2020/05/dstu_42782019_dorozhniy_transport_znaki_nomerni_transportnik.pdf#page=10) — літери спільної форми в українській і латинській абетках.
- [Проєкт зміни № 1 до ДСТУ 4278:2012 (PDF)](https://patrul.in.ua/pdf/dstu-4278.pdf#page=4) — приклади компонування знаків.

## Збірка з вихідних файлів

Потрібні Python 3.10+ та [FontTools](https://github.com/fonttools/fonttools). З кореня репозиторію виконайте такі команди у віртуальному середовищі.

```sh
python3 -m pip install -r requirements.txt
python3 tools/build.py
python3 tools/specimen.py
python3 tools/check.py
```

[`sources/glyphs.json`](sources/glyphs.json) містить кубічні контури у форматі SVG path з віссю Y догори та ширину кроку кожного символу. З них збираються обидва файли шрифту. Ілюстрації генеруються з готового OTF. Для повторної збірки завантажувати нормативні документи не потрібно.

## Ліцензії

- [SIL Open Font License 1.1](OFL.txt) поширюється на власний внесок учасників у цифровий шрифт, зокрема файли TTF, OTF та вихідні контури.
- [MIT](tools/LICENSE) поширюється на код збірки, перевірки й прикладу.

Учасники проєкту не заявляють прав на офіційні документи, стандарти або встановлені ними форми символів. Див. [п. 3 ч. 1 ст. 8 Закону України «Про авторське право і суміжні права»](https://zakon.rada.gov.ua/laws/show/2811-20#Text).
