"""The fixed third-order center H in the arclength and strong-profile charts."""


def third_center(b_squared, chi, h12, h04, h22, h40):
    return (-72*b_squared**2*h04 + 48*b_squared*h12**2 - 24*b_squared*h12*chi
            - 48*b_squared*h12 - 24*b_squared*h22 + 3*b_squared*chi**2
            + 20*b_squared*chi + 12*b_squared + 24*h40)
