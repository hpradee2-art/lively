package com.desiliveness

import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity

/**
 * MainActivity for DesiLiveness Android app.
 *
 * TODO: Implement CameraX + TFLite inference call here
 * - Set up CameraX ImageAnalysis use case
 * - Load TFLite model from assets
 * - Process camera frames through MediaPipe for face detection
 * - Extract ROI and run inference using src.inference.tflite_infer equivalent
 * - Display liveness score and result on UI
 * - Handle permissions (CAMERA)
 */
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        
        // TODO: Initialize CameraX
        // TODO: Load TFLite model
        // TODO: Set up face detection (MediaPipe or ML Kit)
        // TODO: Set up inference pipeline
    }
}

