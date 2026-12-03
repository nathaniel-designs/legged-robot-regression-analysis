#install.packages("readr", "dplyr", "ggplot2", "quantreg")
library(readr)
library(car)
library(dplyr)
library(ggplot2)
library(patchwork)
library(quantreg) # Will be used in the future for time-series data exploration.

analyze_data <- function(input_file){
  robot_data <- read_csv(input_file)
  print(head(robot_data, 10))
  print(summary(robot_data))
  print(colSums(is.na(robot_data)))

  avg_velocity <- mean(robot_data$velocity)
  median_velocity <- median(robot_data$velocity)
  stddev_velocity <- sd(robot_data$velocity)
  min_velocity <- min(robot_data$velocity, na.rm = TRUE)
  max_velocity <- max(robot_data$velocity, na.rm = TRUE)
  range_velocity <- max_velocity-min_velocity

  avg_roll <- mean(robot_data$roll)
  median_roll<- median(robot_data$roll)
  stddev_roll <- sd(robot_data$roll)
  min_roll <- min(robot_data$roll, na.rm = TRUE)
  max_roll <- max(robot_data$roll, na.rm = TRUE)
  range_roll <- max_roll-min_roll

  avg_pitch <- mean(robot_data$pitch)
  median_pitch<- median(robot_data$pitch)
  stddev_pitch <- sd(robot_data$pitch)
  min_pitch <- min(robot_data$pitch, na.rm = TRUE)
  max_pitch <- max(robot_data$pitch, na.rm = TRUE)
  range_pitch <- max_pitch-min_pitch

  avg_instability <- mean(robot_data$instability_index)
  median_instability <- median(robot_data$instability_index)
  stddev_instability <- sd(robot_data$instability_index)
  min_instability <- min(robot_data$instability_index, na.rm = TRUE)
  max_instability <- max(robot_data$instability_index, na.rm = TRUE)
  range_instability <- max_instability-min_instability

  data_exploration_df <- data.frame(
    Statistic = c("Mean", "Median", "Std Dev", "Min", "Max", "Range"),
    Velocity = c(avg_velocity, median_velocity, stddev_velocity, min_velocity, max_velocity, range_velocity),
    Roll = c(avg_roll, median_roll, stddev_roll, min_roll, max_roll, range_roll),
    Pitch = c(avg_pitch, median_pitch, stddev_pitch, min_pitch, max_pitch, range_pitch),
    Instability = c(avg_instability, median_instability, stddev_instability, min_instability, max_instability, range_instability)
  )

  print(data_exploration_df)
  robot_data$environment <- as.factor(robot_data$environment)
  levels(robot_data$environment)

  velocity_hist <- ggplot(robot_data, aes(x=velocity, fill=environment))+
    geom_histogram(bins=30, binwidth=0.02)+
    facet_wrap(~ environment, scales="free_y")+
    labs(title="Histograms of Velocity")
  
  print(velocity_hist)

  roll_hist <- ggplot(robot_data, aes(x=roll, fill=environment))+
    geom_histogram(bins=30, binwidth=0.02)+
    facet_wrap(~ environment, scales="free_y")+
    labs(title="Histograms of Roll")
  
  print(roll_hist)
  
  pitch_hist <- ggplot(robot_data, aes(x=pitch, fill=environment))+
    geom_histogram(bins=30, binwidth=0.02)+
    facet_wrap(~ environment, scales="free_y")+
    labs(title="Histograms of Pitch")
  
  print(pitch_hist)
  
  instability_hist <- ggplot(robot_data, aes(x=instability_index, fill=environment))+
    geom_histogram(bins=30, binwidth=0.02)+
    facet_wrap(~ environment, scales="free_y")+
    labs(title="Histograms of Instability Index")
  
  print(instability_hist)
  
  log1p_instability_hist <- ggplot(robot_data, aes(x=log1p(instability_index), fill=environment))+
    geom_histogram(bins=30, binwidth=0.02)+
    facet_wrap(~ environment, scales="free_y")+
    labs(title="Histograms of Log1p Instability Index")
  
  print(log1p_instability_hist)
  
  vel_vs_instability <- ggplot(robot_data, aes(x=velocity, y=instability_index, color=environment))+
    geom_point(alpha = 0.02, size = 0.8)+
    geom_smooth(method='lm', se=FALSE)+
    coord_cartesian(ylim = c(0, 1.5))+
    theme_minimal()
  vel_vs_log1p_instability <- ggplot(robot_data, aes(x=velocity, y=log1p(instability_index), color=environment))+
    geom_point(alpha = 0.02, size = 0.8)+
    geom_smooth(method='lm', se=FALSE)+
    coord_cartesian(ylim = c(0, 1.5))+
    theme_minimal()
  print((vel_vs_instability + vel_vs_log1p_instability) + plot_layout(guides="collect"))
  
  roll_vs_instability <- ggplot(robot_data, aes(x=roll, y=instability_index, color=environment))+
    geom_point(alpha = 0.02, size = 0.8)+
    geom_smooth(method='lm', se=FALSE)+
    coord_cartesian(ylim = c(0, 1.5))+
    theme_minimal()
  roll_vs_log1p_instability <- ggplot(robot_data, aes(x=roll, y=log1p(instability_index), color=environment))+
    geom_point(alpha = 0.02, size = 0.8)+
    geom_smooth(method='lm', se=FALSE)+
    coord_cartesian(ylim = c(0, 1.5))+
    theme_minimal()
  print((roll_vs_instability + roll_vs_log1p_instability) + plot_layout(guides="collect"))
  
  pitch_vs_instability <- ggplot(robot_data, aes(x=pitch, y=instability_index, color=environment))+
    geom_point(alpha = 0.02, size = 0.8)+
    geom_smooth(method='lm', se=FALSE)+
    coord_cartesian(ylim = c(0, 1.5))+
    theme_minimal()
  pitch_vs_log1p_instability <- ggplot(robot_data, aes(x=pitch, y=log1p(instability_index), color=environment))+
    geom_point(alpha = 0.02, size = 0.8)+
    geom_smooth(method='lm', se=FALSE)+
    coord_cartesian(ylim = c(0, 1.5))+
    theme_minimal()
  print((pitch_vs_instability + pitch_vs_log1p_instability) + plot_layout(guides="collect"))

  boxplot(formula = instability_index ~ environment, data = robot_data, main = "Box Plot of Instability by Environment", xlab = "Environment", ylab = "Instability")
  boxplot(formula = log1p(instability_index) ~ environment, data = robot_data, main = "Box Plot of Log1p Instability by Environment", xlab = "Environment", ylab = " Instability")

  robot_data$log_instability <- log1p(robot_data$instability_index)
  
  model_reduced <- lm(log_instability ~ velocity + roll + pitch + environment, data = robot_data)
  model_full    <- lm(log_instability ~ (velocity + roll + pitch) * environment, data = robot_data)
  
  print(summary(model_full))
  print(anova(model_reduced, model_full))
  print(AIC(model_reduced, model_full))
  print(BIC(model_reduced, model_full))
  
  print(vif(model_reduced))
  
  print(plot(model_full))
  
  rq_95 <- rq(log_instability ~ (velocity + roll + pitch) * environment, tau = 0.95, data = robot_data)
  print(summary(rq_95))

  pdf("images/data_plots.pdf", width = 10, height = 6)
  dev.off()
  
  return(model_full)
}

test <- analyze_data("robot_instability_dataset.csv")