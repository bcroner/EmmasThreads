// Runs EmmasThreads work slots through NOMGR's own trade check.
//   make nomgr NOMGR=../nomgr
// SPDX-License-Identifier: AGPL-3.0-or-later
#include "trade_check.hpp"
#include <cstdio>

int main() {
    using nomgr::OfferSpec;
    // An offer gives the maker's slot (unit 7 or 8) and receives gold units.
    OfferSpec a, b, c;
    a.id = 1; a.gives = {7}; a.receives = {1001}; a.forced = true;
    b.id = 2; b.gives = {7}; b.receives = {1002}; b.forced = true;   // same slot again
    c.id = 3; c.gives = {8}; c.receives = {1003}; c.forced = true;
    const bool two_slots = nomgr::all_can_clear({a, c});
    const bool same_slot = nomgr::all_can_clear({a, b});
    std::printf("two different slots clear: %s\nsame slot sold twice clears: %s\n",
                two_slots ? "yes" : "no", same_slot ? "yes" : "no");
    return (two_slots && !same_slot) ? 0 : 1;
}
