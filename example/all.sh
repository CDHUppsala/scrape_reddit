#!/bin/bash

for arg in The_first_heretic \
    The_first_wall \
    The_flight_of_the_Eisenstein \
    The_lost_and_the_damned \
    The_master_of_mankind \
    The_outcast_dead \
    The_path_of_heaven \
    The_primarchs \
    The_silent_war \
    The_solar_war \
    The_unremembered_empire \
    Titandeath \
    Vengeful_spirit \
    Vulkan_lives \
    War_without_end \
    Warhawk \
    Wolfsbane
do
    ./run_scrape.sh "$arg"
done

