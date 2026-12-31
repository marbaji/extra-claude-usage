from reader import *;from geom import template
t=(template()*255).astype(np.uint8);F=np.float32([[-1,0,49*800/52],[0,1,0]]);f=cv2.warpAffine(t,F,(800,98));x=slice(0,int(48.5*800/52));print('flipped ideal keyboard vs ideal keyboard, share of matching pixels:',np.mean(np.abs(f[:,x].astype(int)-t[:,x])<60).round(3))
