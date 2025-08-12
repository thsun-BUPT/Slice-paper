SemSlice: Semantic Communication-Oriented Network Slicing Framework
Yu Zhou, Lei Feng, Member, IEEE, Fanqin Zhou, Member, IEEE, Yao Sun, Senior Member, IEEE, Tianhang Sun,
Celimuge Wu, Senior Member, IEEE, Wenjing Li, Member, IEEE, Zehui Xiong, Senior Member, IEEE

This is the implementation of SemSlice: Semantic Communication-Oriented Network Slicing Framework

Requirements

See the requirements.txt for the required python packages and run pip install -r requirements.txt to install them.

Run the Code

We have trained the DeepSC model, you can get by loading the link:
Link：https://pan.baidu.com/s/1gGNaAYpBIXfeD9FHFKMUvw 
Password：1234

To implement fitSNR task:
Semslice: python pso_semanslice_SS_fitSNR.py
NetSlice: python pso_netslice_SS_fitSNR.py
Random:   python no_slice_random_SS.py

To implement fitTASK task:
semslice:
5 Tasks:  python pso_semanslice_SS_fit5TASK.py
15 Tasks: python pso_semanslice_SS_fit15TASK.py

Netslice:
5 Tasks:  python pso_netslice_random_SS_fit5TASK.py
15 Tasks: python pso_netslice_random_SS_fit15TASK.py

Random:
5 Tasks:  python no_slice_random_KPI_fit5TASK.py
15 Tasks: python no_slice_random_KPI_fit15TASK.py

To implement Emergency Task:

SemSlice: python emergency_process_semslice.py

NetSlice: python emergency_process_netslice.py

Random: python emergency_process_noslice.py

