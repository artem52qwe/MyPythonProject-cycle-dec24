from app import factory, Settings

assert Settings() is Settings()
events = []
item = factory("regular")
item.subscribe(events.append)
assert item.confirm(3) == 330
assert events == [(Settings().shop, 330)]
assert factory("express").confirm(3) == 405
item.unsubscribe(events.append)
item.confirm(2)
assert len(events) == 1
print("OK")
