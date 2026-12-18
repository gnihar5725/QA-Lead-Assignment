import pytest
from playwright.sync_api import Page, expect

pytestmark = pytest.mark.ui


@pytest.fixture
def practice_page(page: Page):
    page.goto('https://rahulshettyacademy.com/AutomationPractice/',
              wait_until='domcontentloaded')
    return page


def test_radio_button(practice_page):
    radio = practice_page.locator('input[value="radio2"]')
    radio.check()
    expect(radio).to_be_checked()
    expect(practice_page.locator('input[value="radio1"]')).not_to_be_checked()


def test_dropdown(practice_page):
    dropdown = practice_page.locator('#dropdown-class-example')
    dropdown.select_option('option2')
    expect(dropdown).to_have_value('option2')


def test_checkbox(practice_page):
    checkbox = practice_page.locator('#checkBoxOption1')
    checkbox.check()
    expect(checkbox).to_be_checked()
    checkbox.uncheck()
    expect(checkbox).not_to_be_checked()


def test_element_visibility(practice_page):
    field = practice_page.locator('#displayed-text')
    practice_page.locator('#hide-textbox').click()
    expect(field).to_be_hidden()
    practice_page.locator('#show-textbox').click()
    expect(field).to_be_visible()


def test_alert(practice_page):
    practice_page.locator('#name').fill('QA Lead')
    with practice_page.expect_event('dialog') as dialog_info:
        # Handle the dialog immediately so the click can complete.
        practice_page.once('dialog', lambda dialog: dialog.accept())
        practice_page.locator('#alertbtn').click()
    assert 'QA Lead' in dialog_info.value.message
