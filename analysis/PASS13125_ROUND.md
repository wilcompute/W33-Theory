# Pass 13125 (Claude track): a rule for every traveller

Merged on the parallel Life v0.17-v0.20; combined Life v0.21 (claims L192-L197), TOE v0.33 (I20).
1. Balance (toe_pass13125_balance.py): stationary record capacity at fixed event count for every traveller. Supplied (Jacobson 1505.04753), not derived. Fixes h0i=-4Uv, beta=gamma=1, two waves at c. The static model of 13124 satisfies it only for travellers at rest.
2. Capacity (toe_pass13125_capacity.py): S=0.295R^2; first law to 0.5% with an extra term pi phi^2/3 per area for a plain scalar. The first run without that term was wrong by up to 88x.
3. Ticks (toe_pass13125_ticks.py): regular in own time, out of step. Chains equal for up to 5 ticks per particle, slight split at 20. Spread < 3e-6 at Planck spacing. First run counted events before the start (helper `inside` has no sign check; 13123 unaffected, its events start at 0).
4. Copier (toe_pass13125_job.py): page end + look + start mark keeps an exact 16-symbol copier at 36-39% at loss 0.003 (3/3); all other variants lose it. Not found from blank worlds.
Open: a microscopic quiet state that looks alike to all travellers; matter without the surface term; evolution of the three copier aids.
