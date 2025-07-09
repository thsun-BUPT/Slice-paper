
# import torch
# import torch.nn as nn
# import math

# def encoder_delay(model,x,x_mask):
#     encoder_start_event = torch.cuda.Event(enable_timing=True)
#     encoder_end_event = torch.cuda.Event(enable_timing=True)
#     encoder_start_event.record()
#     encoder_output = model.encoder(x,x_mask)
#     encoder_end_event.record()
#     torch.cuda.synchronize()
#     encoder_elapsed_time_ms = encoder_start_event.elapsed_time(encoder_end_event)
#     print(f"Encoder处理时间：{encoder_elapsed_time_ms} 毫秒")

#     return encoder_output

# def decoder_delay(model,trg_data,encoder_output):
#     decoder_start_event = torch.cuda.Event(enable_timing=True)
#     decoder_end_event = torch.cuda.Event(enable_timing=True)
#     decoder_start_event.record()
#     decoder_output = model.decoder(trg_data, encoder_output)
#     decoder_end_event.record()
#     torch.cuda.synchronize()
#     decoder_elapsed_time_ms = decoder_start_event.elapsed_time(decoder_end_event)
#     print(f"Decoder处理时间：{decoder_elapsed_time_ms} 毫秒")

#     return decoder_output

# def transmit_delay(k,L,B,SNR):
#     #SNR是分贝，转换一下
#     SNR = 10**(SNR/10)
#     C= B * math.log2(1+SNR)
#     t=k*L/C

#     return t

# def total_delay(model,x,trg_data,k,L,B,SNR):
#     delay_encoder = encoder_delay(model,x)
#     delay_decoder = decoder_delay(model,trg_data,encoder_output)
#     t = transmit_delay(k,L,B,SNR)
#     total_delay = encoder_elapsed_time_ms + decoder_elapsed_time_ms + t
#     return 

