from dataclasses import dataclass, field
from pathlib import Path

import pinocchio as pin
import pandas as pd

def get_directory() -> Path:
    return (Path.cwd() / "../../models").resolve()
    
@dataclass
class Environment:
    name: str # name of environment
    datasets: list[Path | str] # a list of datasets, which can be found from a file path or just as a string to represent a directory.
    
    # We also want to name them individually.
    def __post_init__(self):
        mapping = {
            "pitch": "pitch",
            "roll": "roll",
            "fwd_velocity": "fwd_velocity",
            "accelerometer": "accelerometer",
            "footforce": "footforce",
            "gyroscope": "gyroscope",
            "position": "position",
            "quaternion": "quaternion",
            "linear_velocity": "linear_velocity",
            "q": "q",
            "dq": "dq",
            "ddq": "ddq"
        }
        
        # Go through each csv in our list of csvs.
        # Turn it into a string.
        # Go through each term in our dictionary.
        # If that term in the dictionary is found in the csv string, set the read_csv equal to the mapped attribute from the dictionary.
        # Break when done.
        
        for csv in self.datasets:
            csv_as_string = str(csv)
            for term, attr in mapping.items():
                if term in csv_as_string:
                    setattr(self, attr, pd.read_csv(csv))
                    break
        
@dataclass
class Robot:
    environments: Environment | list[Environment]
    models_dir: Path = field(default_factory=get_directory)
    urdf: Path = field(init=False)
    urdf_name: str | None = None
    viz: bool = False
    
    def __post_init__(self):
        # Check if any environments were actually passed in.
        if not self.environments:
            raise ValueError("Robot has no environments to provide insightful data.")
        
        # Normalize each environment to be contained in a list, regardless of if only one instance exists.
        if isinstance(self.environments, Environment):
            self.environments = [self.environments]
            
        # Use sets to ensure no duplicate environment names exist.
        seen = set()
        for env in self.environments:
            if env.name in seen:
                raise ValueError(f"Duplicate environment name found: '{env.name}'")
            seen.add(env.name)
        
        # Ensure models_dir exists.
        self.models_dir = Path(self.models_dir).resolve()
        if not self.models_dir.is_dir():
            raise FileNotFoundError(f"Models directory does not exist: {self.models_dir}")
        
        # Check if user passed a specific file into the URDF field.
        if self.urdf_name is not None:
            # Check if file given is actually proper URDF format.
            if not self.urdf_name.endswith('.urdf'):
                raise ValueError(f"Expected a .urdf file, got: '{self.urdf_name}'")
            
            # Check if file given actually exists.
            target_urdf = (self.models_dir / self.urdf_name).resolve()
            if not target_urdf.is_file():
                raise FileNotFoundError(f"URDF file not found: {target_urdf}")
            
            self.urdf = target_urdf
        else:
            # If user didn't pass anything into the URDF field, search for it.
            urdf_files = sorted(self.models_dir.glob("*.urdf"))
            if not urdf_files:
                raise FileNotFoundError(f"No .urdf files found in {self.models_dir}")
            # If multiple URDF files exist, explicitly request the user to choose one.
            if len(urdf_files) > 1:
                raise ValueError(f"Multiple .urdf files found in {self.models_dir}: {[f.name for f in urdf_files]}." 
                                "Please specify 'urdf_name'."
                                )
            self.urdf = urdf_files[0]
    
    def load_models(self):
        if(self.viz):
            model, collision_model, visual_model = pin.buildModelsFromUrdf(
                str(self.urdf), 
                package_dirs=[
                    str(self.models_dir.parent),
                    str(self.models_dir)
                ], 
                root_joint=pin.JointModelFreeFlyer()
            )
            return model, collision_model, visual_model
        else:
            model = pin.buildModelFromUrdf(
                str(self.urdf),
                root_joint=pin.JointModelFreeFlyer()
            )
            return model
        
    def get_environment(self, env_name: str):
        for env in self.environments:
            if(env_name == env.name):
                return env
        raise KeyError(f"Environment '{env_name}' not found. Available: {[e.name for e in self.environments]}")
                
@dataclass
class Simulation:
    """Represents a simulation that can take in a robot object and the data associated with a single environment to calculate instability.
    
    Attributes: 
        robot: Robot object containing the URDF model and its environment datasets.
    
    """
    robot: Robot
    def run(self, env_name: str):
        env = self.robot.get_environment(env_name)
        if(self.robot.viz):
            print(f"Running simulation with visual playback from '{env.name}' environment...")
        else:
            print(f"Running simulation from '{env.name}' environment...")            
        
        
        
        
        
        
        
        
        
        

    

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    urdf: Path
    model: pin.Model
    collision_model: pin.GeometryModel | None = None
    visual_model: pin.GeometryModel | None = None

    
    model: pin.Model = field(init=False)
    collision_model: pin.GeometryModel = field(init=False)
    visual_model: pin.GeometryModel = field(init=False)
    environment: str
    data: tuple[pd.DataFrame, pd.DataFrame]
    
    mass: float = field(init=False)
    weight: float = field(init=False)
    
    def __post_init__(self):
        
        self.weight = (pin.computeTotalMass(self.model))*9.81
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        def load_go1_model():
    notebook_dir = Path.cwd()
    urdf_go1 = (notebook_dir / "../../models/unitree_go1.urdf").resolve() 
    models_dir = urdf_go1.parent

    go1, collision_model, visual_model = pin.buildModelsFromUrdf(
        str(urdf_go1), 
        package_dirs=[
            str(models_dir.parent),
            str(models_dir)
        ], 
        root_joint=pin.JointModelFreeFlyer()
    )
    return go1, collision_model, visual_model
        
    def run(self) -> pd.DataFrame:
        df1, df2 = self.data
        visualize = self.viz
        if(visualize):
            pin.forwardKinematics(self.go1, data, q_pin_rnea[i])
            pin.updateFramePlacements(go1, data)

            i = 1000

            stance_xy = foot_xyz[i, stance_mask[i], :2]
            zmp_xy = df_cleanest.loc[i, ["X_zmp", "Y_zmp"]].to_numpy(dtype=float)

            fig, ax = plt.subplots()

            ax.scatter(foot_xyz[i, :, 0] - foot_xyz[i, :, 0].mean(),
                    foot_xyz[i, :, 1] - foot_xyz[i, :, 1].mean(),
                    alpha=0)  # no-op; coordinates below use the base frame

            base_xy = data.oMi[go1.getJointId("root_joint")].translation[:2]
            feet_xy = foot_xyz[i, :, :2] - base_xy
            stance_xy = feet_xy[stance_mask[i]]

            ax.scatter(feet_xy[:, 0], feet_xy[:, 1], label="Feet")
            ax.scatter(*zmp_xy, marker="x", s=100, label="ZMP")

            if len(stance_xy) >= 3:
                from scipy.spatial import ConvexHull

                hull = ConvexHull(stance_xy)
                polygon = np.vstack([
                    stance_xy[hull.vertices],
                    stance_xy[hull.vertices][0]
                ])
                ax.plot(polygon[:, 0], polygon[:, 1], label="Support polygon")

            ax.set_xlabel("X relative to base (m)")
            ax.set_ylabel("Y relative to base (m)")
            ax.set_aspect("equal")
            ax.legend()
            plt.show()
        return 
    

'''
class whatever:
    whatever: default | None = None

def __post_init__(self):
    if self.whatever is None:
        raise error
    
if our child subclass has required values for its init method, 
you must make it None or whatever default value is possible,
then fix later with post_init to ensure it isnt none afterward, bypassing the inheritance python issues.
'''
