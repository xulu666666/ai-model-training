import torch
from torch import nn

class CRNN(nn.Module):
    """Compact CRNN recognizer; output is log_probs [T,B,C] for CTC."""
    def __init__(self, num_classes, in_channels=1, hidden_size=128):
        super().__init__()
        self.cnn=nn.Sequential(
            nn.Conv2d(in_channels,64,3,1,1),nn.BatchNorm2d(64),nn.ReLU(True),nn.MaxPool2d(2,2),
            nn.Conv2d(64,128,3,1,1),nn.BatchNorm2d(128),nn.ReLU(True),nn.MaxPool2d(2,2),
            nn.Conv2d(128,256,3,1,1),nn.BatchNorm2d(256),nn.ReLU(True),
            nn.Conv2d(256,256,3,1,1),nn.BatchNorm2d(256),nn.ReLU(True),nn.MaxPool2d((2,1),(2,1)),
            nn.Conv2d(256,384,3,1,1),nn.BatchNorm2d(384),nn.ReLU(True),
            nn.Conv2d(384,384,3,1,1),nn.BatchNorm2d(384),nn.ReLU(True),nn.MaxPool2d((2,1),(2,1)),
            nn.Conv2d(384,512,(2,1),1,0),nn.BatchNorm2d(512),nn.ReLU(True))
        self.rnn=nn.LSTM(512,hidden_size,bidirectional=True,num_layers=2,dropout=.1)
        self.fc=nn.Linear(hidden_size*2,num_classes)
    def forward(self,x):
        f=self.cnn(x); f=torch.nn.functional.adaptive_avg_pool2d(f,(1,f.shape[-1]))
        f=f.squeeze(2).permute(2,0,1)
        y,_=self.rnn(f)
        return self.fc(y).log_softmax(2)
