"""Tests for the display utilities module."""

from utils.display import (
    banner,
    section_header,
    success,
    error,
    info,
    code_block,
    story_text,
)


def test_banner_returns_string():
    result = banner("Test Title")
    assert isinstance(result, str)
    assert "Test Title" in result
    assert "═" in result


def test_section_header_returns_string():
    result = section_header("My Section")
    assert isinstance(result, str)
    assert "My Section" in result


def test_success_contains_message():
    result = success("it worked")
    assert isinstance(result, str)
    assert "it worked" in result


def test_error_contains_message():
    result = error("something broke")
    assert isinstance(result, str)
    assert "something broke" in result


def test_info_contains_message():
    result = info("here is some info")
    assert isinstance(result, str)
    assert "here is some info" in result


def test_code_block_wraps_code():
    result = code_block("print('hello')")
    assert isinstance(result, str)
    assert "print('hello')" in result


def test_story_text_contains_message():
    result = story_text("Once upon a time")
    assert isinstance(result, str)
    assert "Once upon a time" in result
    assert "STORY TIME" in result
