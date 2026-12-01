# Reproduce threshold / reproduzir limiar
area=80; hours=8; eta=.8*.9; overhead=24*(5e-6+3.7e-6)
threshold=(20e-6*24+overhead)/(area*hours*eta)*1e6
assert abs(threshold-1.4947916666666667)<1e-9
for density in (0, .5, 2, 17):
    net=area*hours*density*1e-6*eta-overhead
    print(density, net, net-20e-6*24)
