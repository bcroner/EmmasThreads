NOMGR ?= ../nomgr

.PHONY: test sites nomgr
test: sites
	python3 tools/tier.py
	python3 -m unittest discover -s tests
	node --test tests/draft.test.js

# Each site folder is complete on its own, so it gets a copy of the drafting code.
sites:
	cp patterns/draft.js sites/extrazipper/draft.js
	cp patterns/draft.js sites/holidaystoo/draft.js

# Needs a clone of bcroner/NOMGR.
nomgr:
	mkdir -p build
	$(CXX) -std=c++17 -I$(NOMGR) tests/nomgr_check.cpp $(NOMGR)/trade_check.cpp $(NOMGR)/sat2.cpp -o build/nomgr_check
	./build/nomgr_check
