<template>
  <BaseChart :option="chartOption" :height="height" />
</template>

<script setup>
import { computed } from 'vue'
import BaseChart from './BaseChart.vue'

const props = defineProps({
  height: {
    type: String,
    default: '320px'
  }
})

const chartOption = computed(() => ({
  tooltip: {
    trigger: 'axis',
    axisPointer: {
      type: 'shadow'
    },
    backgroundColor: 'rgba(255, 255, 255, 0.95)',
    borderColor: '#e5e7eb',
    borderWidth: 1,
    textStyle: {
      color: '#374151'
    }
  },
  grid: {
    left: '3%',
    right: '4%',
    bottom: '3%',
    containLabel: true
  },
  xAxis: {
    type: 'category',
    data: ['Frontend', 'Backend', 'DevOps', 'Design', 'QA', 'Product'],
    axisLine: {
      lineStyle: {
        color: '#e5e7eb'
      }
    },
    axisLabel: {
      color: '#6b7280'
    }
  },
  yAxis: {
    type: 'value',
    axisLine: {
      show: false
    },
    axisTick: {
      show: false
    },
    splitLine: {
      lineStyle: {
        color: '#f3f4f6',
        type: 'dashed'
      }
    },
    axisLabel: {
      color: '#6b7280'
    }
  },
  series: [
    {
      name: 'Team Members',
      type: 'bar',
      data: [12, 15, 8, 6, 10, 7],
      itemStyle: {
        color: {
          type: 'linear',
          x: 0,
          y: 0,
          x2: 0,
          y2: 1,
          colorStops: [
            {
              offset: 0,
              color: '#6366F1'
            },
            {
              offset: 1,
              color: '#8B5CF6'
            }
          ]
        },
        borderRadius: [8, 8, 0, 0]
      },
      barWidth: '50%',
      emphasis: {
        itemStyle: {
          color: {
            type: 'linear',
            x: 0,
            y: 0,
            x2: 0,
            y2: 1,
            colorStops: [
              {
                offset: 0,
                color: '#818CF8'
              },
              {
                offset: 1,
                color: '#A78BFA'
              }
            ]
          }
        }
      }
    }
  ]
}))
</script>
