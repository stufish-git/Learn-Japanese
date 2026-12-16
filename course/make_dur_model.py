"""Expose the voice model's own duration output beside the audio (needed by lesson.py for the transcript timings)."""
import onnx
from onnx import helper,TensorProto
m=onnx.load('/home/claude/kk/model.onnx')
m.graph.output.append(helper.make_tensor_value_info('/encoder/Round_output_0',TensorProto.FLOAT,None))
onnx.save(m,'/home/claude/kk/model_dur.onnx')
