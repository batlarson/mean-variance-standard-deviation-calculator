import numpy as np

def calculate(list):
  if len(list)<9:
    raise ValueError("List must contain nine numbers.")

  arr = np.array(list)
  converted = arr.reshape(3,3)

  answer = {
    'mean': [np.mean(converted, axis=0).tolist(), np.mean(converted, axis=1).tolist(), np.mean(converted).item()],
    'variance': [np.var(converted, axis=0).tolist(), np.var(converted, axis=1).tolist(), np.var(converted).item()],
    'standard deviation': [np.std(converted, axis=0).tolist(), np.std(converted, axis=1).tolist(), np.std(converted).item()],
    'max': [np.max(converted, axis=0).tolist(), np.max(converted, axis=1).tolist(), np.max(converted).item()],
    'min': [np.min(converted, axis=0).tolist(), np.min(converted, axis=1).tolist(), np.min(converted).item()],
    'sum': [np.sum(converted, axis=0).tolist(), np.sum(converted, axis=1).tolist(), np.sum(converted).item()],
  }
  return answer

