


import time
from pathlib import Path


import eval_ac.core.eval_core as eval_core
import test_mods.examples.input_example as input_example

import in_out.txt_files.rw_txt_files as rw_txt
import in_out.pictures.outside.draw_outside as draw_outside



def test_eval_main():

    start_time = time.perf_counter()

    ac_def = input_example.return_input_file()
    ac_dict = eval_core.eval_aircraft(ac_def)

    time_elapsed = (time.perf_counter() - start_time) * 1000

    #
    # output
    #

    out_path = Path("test/test_eval/eval_out.json")
    rw_txt.write_json_file(ac_dict, out_path)

    print(f"Time elapsed for test_eval_main(): {time_elapsed:.4f} milli-seconds")

    #draw_outside.draw_outside_main(ac_dict["geo"])
