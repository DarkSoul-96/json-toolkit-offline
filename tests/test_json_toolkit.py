import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__),".."))
from json_toolkit import format_json, minify_json, query, stats, load
import pytest
def test_format(): assert json.loads(format_json('{"a":1}'))=={"a":1}
def test_format_indent(): assert '\n  "a"' in format_json('{"a":1}')
def test_minify(): assert minify_json('{ "a" : 1 }')=='{"a":1}'
def test_arabic_kept(): assert "محمد" in format_json('{"name":"محمد"}')
def test_query_nested(): assert query('{"user":{"name":"Dark"}}',"user.name")=="Dark"
def test_query_list(): assert query('{"items":[10,20]}',"items.1")==20
def test_query_root(): assert query('{"a":1}',".")=={"a":1}
def test_query_missing():
    with pytest.raises(ValueError): query('{"a":1}',"b")
def test_invalid():
    with pytest.raises(ValueError): load("{bad")
def test_invalid_position():
    with pytest.raises(ValueError, match="line"): load("{\n bad}")
def test_stats(): assert stats('{"a":[1,2]}')["keys"]==1
