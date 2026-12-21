# json-toolkit-offline — format, check and query JSON without pasting it online

[![CI](https://github.com/DarkSoul-96/json-toolkit-offline/actions/workflows/ci.yml/badge.svg)](https://github.com/DarkSoul-96/json-toolkit-offline/actions/workflows/ci.yml)

**Your JSON may contain tokens and private data — format, validate, minify and query it locally instead of pasting it into a website. Offline, no dependencies.**
**الـJSON بتاعك ممكن يكون فيه بيانات خاصة — نسّقه وافحصه واسأل جواه محليًا بدل ما تلزقه في موقع. أوفلاين ومن غير مكتبات.**

## Try it | جرّبها

```bash
echo '{"user":{"name":"Dark"}}' | python3 json_toolkit.py format
echo '{"user":{"name":"Dark"}}' | python3 json_toolkit.py query user.name
python3 json_toolkit.py check data.json
python3 json_toolkit.py minify data.json
python3 json_toolkit.py stats data.json
```

Invalid JSON reports the exact line and column instead of a vague failure.

## Tests

```bash
python3 -m pytest tests/ -q
```

## Transparency | الشفافية

Built with AI assistance and published under Mohamed's (Dark Soul) supervision and review — not hand-written by him, and never claimed otherwise.
اتعملت بمساعدة الذكاء الاصطناعي واتنشرت تحت إشراف محمد (Dark Soul) ومراجعته — مش مكتوبة بإيده ومش بندّعي غير كده.

MIT License. ⭐ If it helped you, a star helps other learners find it.
