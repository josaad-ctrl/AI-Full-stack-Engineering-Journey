from backend_api_engineering.restful_resource_management.main import ResourceStore
import pytest

def test_lifecycle():
    store=ResourceStore(); assert store.create("Notes")["id"]==1
    assert store.replace(1,"New")["title"]=="New"
    store.delete(1)
    with pytest.raises(KeyError): store.get(1)
def test_ids():
    store=ResourceStore(); store.create("A"); store.delete(1); assert store.create("B")["id"]==2
