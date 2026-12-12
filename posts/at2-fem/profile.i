# x is the dimensionless coordinate x/ell
[Mesh]
  type = GeneratedMesh
  dim = 1
  nx = 12
  xmax = 6
[]
[Variables]
  [d]
    order = FIRST
    family = LAGRANGE
  []
[]
[Kernels]
  [gradient]
    type = Diffusion
    variable = d
  []
  [local]
    type = Reaction
    variable = d
  []
[]
[BCs]
  [center]
    type = DirichletBC
    variable = d
    boundary = left
    value = 1
  []
  [far]
    type = DirichletBC
    variable = d
    boundary = right
    value = 0.00247875217666636
  []
[]
[Executioner]
  type = Steady
  solve_type = NEWTON
  nl_abs_tol = 1e-12
[]
[Postprocessors]
  [d_at_one]
    type = PointValue
    variable = d
    point = '1 0 0'
  []
[]
[Outputs]
  csv = true
[]
