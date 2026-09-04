from datetime import datetime

from src.models.account import Account
from src.services.search_service import SearchService


def test_search_by_title():
    account1 = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    account2 = Account(
        title="Google",
        username="amir",
        email="amir@gmail.com",
        password="secret",
        website_url="https://google.com",
        category="Personal",
        notes="Google account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    accounts = [account1, account2]

    results = SearchService.search(accounts, "GitHub")

    assert results == [account1]


def test_search_by_username():
    account1 = Account(
        title="GitHub",
        username="amir_github",
        email="amir@example.com",
        password="secret",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    account2 = Account(
        title="Google",
        username="google_user",
        email="amir@gmail.com",
        password="secret",
        website_url="https://google.com",
        category="Personal",
        notes="Google account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    accounts = [account1, account2]

    results = SearchService.search(accounts, "amir_github")

    assert results == [account1]


def test_search_is_case_insensitive():
    account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account],
        "github",
    )

    assert results == [account]


def test_search_by_partial_text():
    account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account],
        "hub",
    )

    assert results == [account]


def test_search_by_email():
    account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account],
        "example.com",
    )

    assert results == [account]


def test_search_by_website_url():
    account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account],
        "github.com",
    )

    assert results == [account]


def test_search_by_category():
    account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account],
        "development",
    )

    assert results == [account]


def test_search_by_notes():
    account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret",
        website_url="https://github.com",
        category="Development",
        notes="Personal GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account],
        "personal github",
    )

    assert results == [account]


def test_search_with_no_match():
    account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret",
        website_url="https://github.com",
        category="Development",
        notes="Personal GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account],
        "facebook",
    )

    assert results == []


def test_search_returns_multiple_matching_accounts():
    account1 = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret1",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    account2 = Account(
        title="GitLab",
        username="developer",
        email="dev@example.com",
        password="secret2",
        website_url="https://gitlab.com",
        category="Development",
        notes="GitLab account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    account3 = Account(
        title="Facebook",
        username="amir_fb",
        email="amir.fb@example.com",
        password="secret3",
        website_url="https://facebook.com",
        category="Social",
        notes="Facebook account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account1, account2, account3],
        "development",
    )

    assert results == [account1, account2]


def test_search_with_empty_query_returns_all_accounts():
    account1 = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret1",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    account2 = Account(
        title="Facebook",
        username="amir_fb",
        email="amir.fb@example.com",
        password="secret2",
        website_url="https://facebook.com",
        category="Social",
        notes="Facebook account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    accounts = [account1, account2]

    results = SearchService.search(
        accounts,
        "",
    )

    assert results == accounts


def test_search_with_whitespace_query_returns_all_accounts():
    account1 = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret1",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    account2 = Account(
        title="Facebook",
        username="amir_fb",
        email="amir.fb@example.com",
        password="secret2",
        website_url="https://facebook.com",
        category="Social",
        notes="Facebook account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    accounts = [account1, account2]

    results = SearchService.search(
        accounts,
        "     ",
    )

    assert results == accounts


def test_search_handles_none_values():
    account = Account(
        title="GitHub",
        username="amir",
        email=None,
        password="secret",
        website_url=None,
        category=None,
        notes=None,
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account],
        "github",
    )

    assert results == [account]


def test_search_does_not_return_duplicate_accounts():
    account = Account(
        title="GitHub",
        username="github_user",
        email="github@example.com",
        password="secret",
        website_url="https://github.com",
        category="Development",
        notes="GitHub development account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account],
        "github",
    )

    assert results == [account]


def test_search_does_not_search_password():
    account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="SuperSecret123",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [account],
        "SuperSecret123",
    )

    assert results == []


def test_search_returns_only_matching_accounts():
    matching_account = Account(
        title="GitHub",
        username="amir",
        email="amir@example.com",
        password="secret1",
        website_url="https://github.com",
        category="Development",
        notes="GitHub account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    non_matching_account = Account(
        title="Facebook",
        username="amir_fb",
        email="amir.fb@example.com",
        password="secret2",
        website_url="https://facebook.com",
        category="Social",
        notes="Facebook account",
        favorite=False,
        archived=False,
        created_at=datetime.now(),
        updated_at=datetime.now(),
    )

    results = SearchService.search(
        [matching_account, non_matching_account],
        "github",
    )

    assert results == [matching_account]