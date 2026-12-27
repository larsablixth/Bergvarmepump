SRC = ../components/heatpump/hp_core.cpp
test: /tmp/hp_test
	/tmp/hp_test
/tmp/hp_test: test_core.cpp sim.h $(SRC) ../components/heatpump/hp_core.h
	$(CXX) -std=c++17 -O2 -Wall -Wextra test_core.cpp $(SRC) -o $@
.PHONY: test
