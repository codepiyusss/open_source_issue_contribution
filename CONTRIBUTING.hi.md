# issue में योगदान करना

मदद करने के लिए धन्यवाद! यह गाइड आपको आपके पहले pull request तक ले जाती है।

## 1. एक issue खोजें

pull requests की समीक्षा कैसे करें, इसके लिए कृपया हमारी [Reviewing Guide](docs/REVIEWING.md) देखें।
- [खुले issues](../../issues) ब्राउज़ करें और `good first issue` से फ़िल्टर करें।
- repository के labels को समझने के लिए [Labels Guide](docs/LABELS.md) देखें।
- issue पर कमेंट करके उसे claim करें। किसी maintainer के आपको assign करने का इंतज़ार करें।
- हर issue के लिए एक ही व्यक्ति। अगर 5 दिन तक कोई गतिविधि नहीं होती, तो इसे किसी और को reassign किया जा सकता है।
- तय नहीं कर पा रहे कि कौन सा issue चुनें? [Choosing an issue](docs/CHOOSING_AN_ISSUE.md) देखें।

## 2. स्थानीय रूप से सेटअप करें
```bash
git clone https://github.com/<your-username>/issue.git
cd issue
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -e ".[dev]"
pytest
```
सभी tests पास होने चाहिए (ज्ञात bugs `xfail` के रूप में दिखते हैं)।

Git में नए हैं? जल्दी command reference के लिए [Git Cheat Sheet](docs/GIT_CHEATSHEET.md) देखें। कभी test नहीं लिखा? [Testing with pytest](docs/TESTING.md) से शुरू करें। fork या pull request जैसे GitHub शब्दों में नए हैं? [Glossary](docs/GLOSSARY.md) देखें।

## Pre-commit hooks

pre-commit इंस्टॉल करें:

```bash
pip install pre-commit
```

git hooks इंस्टॉल करें:

```bash
pre-commit install
```

सभी files पर hooks चलाएँ:

```bash
pre-commit run --all-files
```

## 3. अपना बदलाव करें
```bash
git checkout -b fix-short-description
```
- bug ठीक करें या feature बनाएँ।
- अपने issue को कवर करने वाले test से **`@pytest.mark.xfail` marker हटाएँ**।
- नए features के लिए tests जोड़ें।
- बदलाव छोटे रखें और एक ही issue पर केंद्रित रहें।

## 4. अपने काम की जाँच करें
```bash
pytest
```

## 5. Commit और push करें

स्पष्ट संदेश लिखें:
```bash
git commit -m "Fix: ignore extra spaces in count_words (closes #3)"
git push origin fix-short-description
```

## 6. Pull Request खोलें

PR template भरें और `Closes #<issue-number>` लिखें। एक maintainer इसकी समीक्षा करेंगे, आमतौर पर कुछ दिनों के भीतर।

## अक्सर पूछे जाने वाले प्रश्न

### मैं अपने fork को अप टू डेट कैसे रखूँ?

पहले सुनिश्चित करें कि आपका working tree साफ़ है। branch बदलने से पहले किसी भी uncommitted बदलाव को commit या stash करें।

अगर आपने मूल repository को remote के रूप में पहले से नहीं जोड़ा है, तो उसे एक बार जोड़ें:

```bash
git remote add upstream https://github.com/codepiyusss/open_source_issue_contribution.git
```

मूल repository से नवीनतम बदलाव fetch करें और उन्हें अपनी local `main` branch में merge करें:

```bash
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

यह आपके fork की `main` branch को मूल repository के नवीनतम बदलावों से अपडेट कर देता है।

### मैं merge conflict कैसे हल करूँ?

merge conflicts तब होते हैं जब Git बदलावों को अपने आप नहीं जोड़ पाता।

1. conflicted files की पहचान करने के लिए `git status` चलाएँ।
2. हर conflicted file खोलें और conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`) देखें।
3. सही बदलाव रखने के लिए files को संपादित करें और conflict markers हटा दें।
4. हल की गई files को stage करें:

```bash
git add <file-name>
```

5. merge पूरा करें:

```bash
git merge --continue
```

अगर इसके बजाय merge रद्द करना चाहते हैं, तो `git merge --abort` चलाएँ।

### अगर CI fail हो जाए तो मुझे क्या करना चाहिए?

1. GitHub पर अपना pull request खोलें।
2. fail हुए status checks देखें और संबंधित logs खोलें।
3. विफलता का कारण पहचानें।
4. जहाँ संभव हो, issue को स्थानीय रूप से reproduce करें और ठीक करें।
5. बदलाव push करने से पहले संबंधित tests चलाएँ।

issue ठीक करने के बाद, अपने बदलावों को stage, commit और push करें:

```bash
pytest
git add <file-name>
git commit -m "Fix failing CI checks"
git push origin <your-branch-name>
```

अगर विफलता आपके बदलावों से असंबंधित है, तो logs जाँचें और maintainer से मार्गदर्शन माँगें। पहली कोशिश में लाल check आना सामान्य है — fail हुए run को पढ़ने और उसे स्थानीय रूप से reproduce करने के लिए [When CI fails](docs/WHEN_CI_FAILS.md) देखें।

### पहले से खुले pull request में और बदलाव कैसे जोड़ूँ?

आपको दूसरा pull request खोलने की ज़रूरत नहीं है।

1. अपने मौजूदा pull request से जुड़ी branch पर switch करें:

```bash
git switch <your-branch-name>
```

2. अपने अतिरिक्त बदलाव करें।
3. उन्हें stage और commit करें:

```bash
git add <file-name>
git commit -m "Update contribution"
```

4. उसी branch पर push करें:

```bash
git push origin <your-branch-name>
```

GitHub आपके मौजूदा pull request को नए commits के साथ अपने आप अपडेट कर देगा।

## Style
- Python 3.8+ रखें और PEP 8 का पालन करें।
- नए functions में docstrings जोड़ें।
- अपने issue से असंबंधित code को reformat न करें।

## Not allowed
- सिर्फ़ whitespace वाले या खाली PRs।
- कई असंबंधित files बदलना।
- बदलाव की समझ के बिना AI से बनाए गए bulk PRs।

सवाल हैं? issue thread में पूछें। कोई भी सवाल बहुत बुनियादी नहीं होता।
