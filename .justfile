run file:
	.venv/bin/python {{file}}

plot file:
	.venv/bin/python {{file}}
	mcat --opts 'center=false,width=30%' plot.png 
